<?php
/**
 * Fichiers des formations : stockage privé et diffusion contrôlée.
 *
 * LE PIÈGE ÉVITÉ
 * --------------
 * La médiathèque WordPress produit des URL publiques et permanentes. Un
 * document payant (modèle de politique, matrice RACI) partagé une seule fois
 * y deviendrait accessible à n'importe qui, sans compte ni achat.
 *
 * Ici, chaque fichier est rangé dans uploads/normaprep-prive/, sous une clé
 * aléatoire SANS extension, et n'est jamais servi directement par le serveur
 * web : il passe par servir(), qui vérifie que la personne connectée possède
 * une formation contenant le module du fichier.
 *
 * Protection du dossier : un .htaccess interdit l'accès direct sous Apache.
 * Sous Nginx, il est ignoré ; il faut alors une règle serveur, par exemple :
 *
 *     location ^~ /wp-content/uploads/normaprep-prive/ { deny all; }
 *
 * Même sans elle, les noms sont aléatoires (32 caractères hexadécimaux) et
 * ne sont jamais publiés : seule l'URL contrôlée apparaît dans les pages.
 *
 * @package NormaPrep_Quiz
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class NPQ_Fichiers {

    /** Paramètre d'URL portant la clé du fichier demandé. */
    const PARAM = 'npq_fichier';

    /** Préfixe des URL internes stockées dans le contenu des sections. */
    const SCHEMA = 'npq-fichier://';

    /** Taille maximale d'un fichier importé, en octets (20 Mo). */
    const TAILLE_MAX = 20971520;

    /**
     * Formats acceptés : extension => [ type MIME, nature ].
     *
     * Le SVG est exclu : c'est du XML qui peut porter du script, et il
     * s'exécuterait dans l'origine du site s'il était ouvert directement.
     */
    const TYPES = [
        'png'  => [ 'image/png', 'image' ],
        'jpg'  => [ 'image/jpeg', 'image' ],
        'jpeg' => [ 'image/jpeg', 'image' ],
        'gif'  => [ 'image/gif', 'image' ],
        'webp' => [ 'image/webp', 'image' ],
        'pdf'  => [ 'application/pdf', 'document' ],
        'docx' => [ 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'document' ],
        'xlsx' => [ 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', 'document' ],
        'pptx' => [ 'application/vnd.openxmlformats-officedocument.presentationml.presentation', 'document' ],
        'odt'  => [ 'application/vnd.oasis.opendocument.text', 'document' ],
        'ods'  => [ 'application/vnd.oasis.opendocument.spreadsheet', 'document' ],
        'odp'  => [ 'application/vnd.oasis.opendocument.presentation', 'document' ],
    ];

    public static function init() {
        // « init » plutôt que « template_redirect » : on répond avant que
        // WordPress ne cherche une page, et l'utilisateur est déjà connu.
        add_action( 'init', [ __CLASS__, 'servir' ], 20 );
    }

    /* =====================================================================
     * STOCKAGE
     * ===================================================================== */

    /**
     * Dossier privé, créé et protégé au premier usage.
     *
     * @return string Chemin absolu, sans barre finale.
     */
    public static function dossier() {
        $uploads = wp_upload_dir( null, false );
        $dossier = trailingslashit( $uploads['basedir'] ) . 'normaprep-prive';

        if ( ! is_dir( $dossier ) ) {
            wp_mkdir_p( $dossier );
        }
        if ( ! file_exists( $dossier . '/.htaccess' ) ) {
            file_put_contents(
                $dossier . '/.htaccess',
                "# Fichiers de formation NormaPrep : servis uniquement par le plugin.\n"
                . "<IfModule mod_authz_core.c>\n    Require all denied\n</IfModule>\n"
                . "<IfModule !mod_authz_core.c>\n    Deny from all\n</IfModule>\n"
            );
        }
        if ( ! file_exists( $dossier . '/index.php' ) ) {
            file_put_contents( $dossier . '/index.php', "<?php\n// Silence.\n" );
        }
        return $dossier;
    }

    /**
     * Le fichier est-il acceptable (format, taille) ?
     *
     * Méthode pure, sans accès à WordPress : l'analyse de l'import s'en sert
     * avant toute écriture.
     *
     * @param string $chemin Chemin absolu.
     * @return string|null Message d'erreur, ou null si le fichier est accepté.
     */
    public static function verifier( $chemin ) {
        if ( ! is_file( $chemin ) ) {
            return 'fichier introuvable';
        }
        $ext = strtolower( pathinfo( $chemin, PATHINFO_EXTENSION ) );
        if ( ! isset( self::TYPES[ $ext ] ) ) {
            return "format « .{$ext} » non accepté";
        }
        if ( filesize( $chemin ) > self::TAILLE_MAX ) {
            return 'fichier trop volumineux (20 Mo au maximum)';
        }
        return null;
    }

    /**
     * Enregistre (ou met à jour) le fichier d'un module, et renvoie sa clé.
     *
     * La clé est attachée au couple (module, chemin source) : réimporter le
     * même fichier, modifié ou non, garde la même clé, donc la même URL.
     *
     * @param int    $module_id
     * @param string $source Chemin relatif au dossier du module (ex. images/a.png).
     * @param string $chemin Chemin absolu du fichier à copier.
     * @return string|WP_Error
     */
    public static function enregistrer( $module_id, $source, $chemin ) {
        $erreur = self::verifier( $chemin );
        if ( $erreur ) {
            return new WP_Error( 'npq_fichier', $source . ' : ' . $erreur );
        }

        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;

        $ext       = strtolower( pathinfo( $chemin, PATHINFO_EXTENSION ) );
        list( $mime, $nature ) = self::TYPES[ $ext ];
        $empreinte = md5_file( $chemin );
        $dossier   = self::dossier();

        $existant = $wpdb->get_row( $wpdb->prepare(
            "SELECT id, cle, empreinte FROM {$p}fichier WHERE module_id = %d AND source = %s",
            $module_id, $source
        ), ARRAY_A );

        $cle = $existant ? $existant['cle'] : bin2hex( random_bytes( 16 ) );
        $destination = $dossier . '/' . $cle;

        $a_copier = ! $existant
                 || $existant['empreinte'] !== $empreinte
                 || ! file_exists( $destination );

        if ( $a_copier && ! copy( $chemin, $destination ) ) {
            return new WP_Error( 'npq_fichier', $source . ' : copie impossible dans le stockage privé' );
        }

        $donnees = [
            'module_id' => (int) $module_id,
            'source'    => $source,
            'nature'    => $nature,
            'nom'       => basename( $source ),
            'mime'      => $mime,
            'taille'    => (int) filesize( $chemin ),
            'empreinte' => $empreinte,
        ];

        if ( $existant ) {
            $wpdb->update( "{$p}fichier", $donnees, [ 'id' => (int) $existant['id'] ] );
        } else {
            $donnees['cle'] = $cle;
            $wpdb->insert( "{$p}fichier", $donnees );
        }

        return $cle;
    }

    /**
     * Documents téléchargeables d'un module (hors images du contenu).
     *
     * @param int $module_id
     * @return array Lignes : cle, nom, mime, taille.
     */
    public static function documents_du_module( $module_id ) {
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;
        return (array) $wpdb->get_results( $wpdb->prepare(
            "SELECT cle, nom, mime, taille FROM {$p}fichier
             WHERE module_id = %d AND nature = 'document' AND source LIKE %s
             ORDER BY nom ASC",
            $module_id,
            $wpdb->esc_like( 'documents/' ) . '%'
        ), ARRAY_A );
    }

    /* =====================================================================
     * URL
     * ===================================================================== */

    /** URL contrôlée d'un fichier. */
    public static function url( $cle ) {
        return add_query_arg( self::PARAM, rawurlencode( $cle ), home_url( '/' ) );
    }

    /**
     * Remplace les URL internes (npq-fichier://clé) du contenu stocké par les
     * URL contrôlées. Le contenu ne porte ainsi aucune adresse du site : il
     * survit à un changement de domaine.
     *
     * @param string $html
     * @return string
     */
    public static function reecrire( $html ) {
        return preg_replace_callback(
            '#' . preg_quote( self::SCHEMA, '#' ) . '([a-f0-9]{32})#',
            static function ( $m ) {
                return esc_url( self::url( $m[1] ) );
            },
            (string) $html
        );
    }

    /* =====================================================================
     * DIFFUSION
     * ===================================================================== */

    /**
     * Sert le fichier demandé, après contrôle d'accès. Ne fait rien si la
     * requête ne porte pas le paramètre.
     */
    public static function servir() {
        if ( ! isset( $_GET[ self::PARAM ] ) ) {
            return;
        }

        $cle = strtolower( (string) wp_unslash( $_GET[ self::PARAM ] ) );
        if ( ! preg_match( '/^[a-f0-9]{32}$/', $cle ) ) {
            self::refuser( 404, 'Fichier introuvable.' );
        }

        if ( ! is_user_logged_in() ) {
            self::refuser( 403, 'Connectez-vous pour accéder à ce fichier.' );
        }

        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;

        $fichier = $wpdb->get_row( $wpdb->prepare(
            "SELECT * FROM {$p}fichier WHERE cle = %s", $cle
        ), ARRAY_A );
        if ( ! $fichier ) {
            self::refuser( 404, 'Fichier introuvable.' );
        }

        if ( ! NPQ_Formation::peut_voir_module( (int) $fichier['module_id'] ) ) {
            self::refuser( 403, 'Ce fichier fait partie d\'une formation à laquelle vous n\'avez pas accès.' );
        }

        $chemin = self::dossier() . '/' . $cle;
        if ( ! is_file( $chemin ) ) {
            self::refuser( 404, 'Fichier introuvable.' );
        }

        // Une image s'affiche dans la page ; un PDF s'ouvre dans le
        // navigateur ; tout le reste se télécharge.
        $en_ligne = ( $fichier['nature'] === 'image' || $fichier['mime'] === 'application/pdf' );
        $nom      = $fichier['nom'];
        $nom_ascii = preg_replace( '/[^A-Za-z0-9._-]/', '_', remove_accents( $nom ) );

        header( 'Content-Type: ' . $fichier['mime'] );
        header( 'Content-Length: ' . filesize( $chemin ) );
        header( 'X-Content-Type-Options: nosniff' );
        // Le fichier est privé : ni proxy partagé ni CDN ne doit le garder.
        header( 'Cache-Control: private, max-age=3600' );
        header( sprintf(
            'Content-Disposition: %s; filename="%s"; filename*=UTF-8\'\'%s',
            $en_ligne ? 'inline' : 'attachment',
            $nom_ascii,
            rawurlencode( $nom )
        ) );

        if ( ob_get_level() ) {
            ob_end_clean();
        }
        readfile( $chemin );
        exit;
    }

    /** Réponse d'erreur courte, sans page du thème. */
    private static function refuser( $code, $message ) {
        status_header( $code );
        nocache_headers();
        header( 'Content-Type: text/plain; charset=utf-8' );
        echo $message;
        exit;
    }

    /** Taille lisible (« 1,2 Mo »). */
    public static function taille_lisible( $octets ) {
        $octets = (int) $octets;
        if ( $octets >= 1048576 ) {
            return number_format_i18n( $octets / 1048576, 1 ) . ' Mo';
        }
        return max( 1, (int) round( $octets / 1024 ) ) . ' Ko';
    }
}
