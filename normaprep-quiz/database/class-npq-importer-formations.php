<?php
/**
 * Import des formations depuis le dossier formations/ du plugin.
 *
 * ORGANISATION DES FICHIERS (détail dans formations/README.md)
 * -------------------------------------------------------------
 *
 *   formations/
 *     GOUV-TC/                         un dossier par formation (produit)
 *       _formation.json                code, nom, résumé, liste des modules
 *     modules/
 *       GOUV-02-politique/             un dossier par module (nom libre)
 *         _module.json                 ref, titre, niveau, prérequis…
 *         01-role-de-la-politique/     un dossier par chapitre, numéroté
 *           _chapitre.json             optionnel : { "titre": "…" }
 *           01-pourquoi.md             une section par fichier, numérotée
 *         images/                      images du contenu
 *         documents/                   documents téléchargeables
 *
 * Les dossiers dont le nom commence par « _ » sont ignorés (modèles,
 * brouillons). Le dossier formations/_exemple/ sert de référence.
 *
 * DEUX TEMPS : ANALYSER, PUIS ÉCRIRE
 * ----------------------------------
 * analyser() lit TOUT et vérifie TOUT sans rien écrire : références en
 * double, prérequis inconnus, cycles entre modules, images manquantes,
 * formats refusés. Si une seule erreur est trouvée, rien n'est importé.
 * Un import à moitié fait laisserait un arbre incohérent sous les yeux des
 * apprenants ; mieux vaut ne rien changer et dire pourquoi.
 *
 * analyser() n'appelle aucune fonction WordPress : on peut le lancer en
 * ligne de commande pour vérifier un module avant de le livrer.
 *
 * REJOUABLE
 * ---------
 * Chaque module, chapitre et section porte une référence stable. Réimporter
 * met à jour le texte sans toucher à la progression des apprenants. Ce qui a
 * disparu des fichiers est ARCHIVÉ (masqué), pas supprimé : la progression
 * qui s'y rattache reste en base.
 *
 * @package NormaPrep_Quiz
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class NPQ_Importer_Formations {

    const TRANSIENT_RAPPORT = 'npq_rapport_import_formations';

    /** Forme d'une référence : lettres, chiffres, tirets, soulignés. */
    const MOTIF_REF = '/^[A-Za-z0-9][A-Za-z0-9_-]{0,48}$/';

    const VALIDATIONS = [ 'aucune', 'lu', 'quiz' ];

    /** Préfixe provisoire des fichiers dans le HTML, avant attribution des clés. */
    const SOURCE = 'npq-source:';

    public static function init() {
        add_action( 'admin_post_npq_importer_formations', [ __CLASS__, 'traiter_import' ] );

        if ( defined( 'WP_CLI' ) && WP_CLI ) {
            WP_CLI::add_command( 'normaprep importer-formations', [ __CLASS__, 'commande_cli' ] );
        }
    }

    /** Dossier racine du contenu des formations. */
    public static function racine() {
        return NPQ_PATH . 'formations';
    }

    /* =====================================================================
     * ANALYSE (sans écriture, sans WordPress)
     * ===================================================================== */

    /**
     * Lit et vérifie l'ensemble du contenu.
     *
     * @param string|null $racine
     * @return array [ 'formations' => [...], 'modules' => [ref => ...], 'erreurs' => string[] ]
     */
    public static function analyser( $racine = null ) {
        $racine   = rtrim( $racine ?: self::racine(), '/' );
        $erreurs  = [];
        $modules  = [];
        $formations = [];
        $refs_sections = []; // ref => emplacement, pour détecter les doublons

        if ( ! is_dir( $racine ) ) {
            return [ 'formations' => [], 'modules' => [], 'erreurs' => [ "Dossier introuvable : {$racine}" ] ];
        }

        // --- Modules ---
        $dossier_modules = $racine . '/modules';
        foreach ( self::sous_dossiers( $dossier_modules ) as $nom ) {
            $module = self::analyser_module( $dossier_modules . '/' . $nom, $nom, $erreurs, $refs_sections );
            if ( ! $module ) {
                continue;
            }
            if ( isset( $modules[ $module['ref'] ] ) ) {
                $erreurs[] = "modules/{$nom} : la référence « {$module['ref']} » est déjà utilisée par modules/{$modules[ $module['ref'] ]['dossier']}.";
                continue;
            }
            $modules[ $module['ref'] ] = $module;
        }

        // --- Prérequis : existence, puis absence de cycle ---
        foreach ( $modules as $ref => $m ) {
            foreach ( $m['prerequis'] as $pre ) {
                if ( $pre === $ref ) {
                    $erreurs[] = "Module {$ref} : il ne peut pas être son propre prérequis.";
                } elseif ( ! isset( $modules[ $pre ] ) ) {
                    $erreurs[] = "Module {$ref} : prérequis « {$pre} » inconnu.";
                }
            }
        }
        $cycle = self::cycle( $modules );
        if ( $cycle ) {
            $erreurs[] = 'Prérequis en boucle : ' . implode( ' → ', $cycle ) . '. Un module ne peut pas, même indirectement, être son propre prérequis.';
        }

        // --- Formations ---
        $codes = [];
        foreach ( self::sous_dossiers( $racine ) as $nom ) {
            if ( $nom === 'modules' ) {
                continue;
            }
            $chemin = "{$nom}/_formation.json";
            $json   = self::lire_json( $racine . '/' . $chemin, $erreurs );
            if ( $json === null ) {
                continue;
            }
            $f    = $json['formation'] ?? [];
            $code = strtoupper( trim( (string) ( $f['code'] ?? '' ) ) );
            $nomf = trim( (string) ( $f['nom'] ?? '' ) );

            if ( ! preg_match( self::MOTIF_REF, $code ) ) {
                $erreurs[] = "{$chemin} : « formation.code » absent ou invalide (lettres, chiffres, tirets).";
                continue;
            }
            if ( $nomf === '' ) {
                $erreurs[] = "{$chemin} : « formation.nom » est obligatoire.";
                continue;
            }
            if ( isset( $codes[ $code ] ) ) {
                $erreurs[] = "{$chemin} : le code {$code} est déjà utilisé par {$codes[ $code ]}.";
                continue;
            }
            $codes[ $code ] = $chemin;

            $deblocage = $f['deblocage'] ?? 'conseille';
            if ( ! in_array( $deblocage, [ 'conseille', 'strict' ], true ) ) {
                $erreurs[] = "{$chemin} : « deblocage » doit valoir « conseille » ou « strict ».";
                $deblocage = 'conseille';
            }

            $liste = $json['modules'] ?? [];
            if ( ! is_array( $liste ) || empty( $liste ) ) {
                $erreurs[] = "{$chemin} : la liste « modules » est vide.";
                $liste = [];
            }
            $vus = [];
            foreach ( $liste as $ref ) {
                $ref = (string) $ref;
                if ( ! isset( $modules[ $ref ] ) ) {
                    $erreurs[] = "{$chemin} : module « {$ref} » introuvable dans formations/modules/.";
                }
                if ( isset( $vus[ $ref ] ) ) {
                    $erreurs[] = "{$chemin} : module « {$ref} » listé deux fois.";
                }
                $vus[ $ref ] = true;
            }

            $formations[] = [
                'code'      => $code,
                'nom'       => $nomf,
                'resume'    => trim( (string) ( $f['resume'] ?? '' ) ),
                'deblocage' => $deblocage,
                'modules'   => array_values( array_unique( array_map( 'strval', $liste ) ) ),
                'dossier'   => $nom,
            ];
        }

        // Travail restant signalé par les blocs :::a-faire, module par module.
        $a_faire = [];
        foreach ( $modules as $m ) {
            foreach ( $m['chapitres'] as $c ) {
                foreach ( $c['sections'] as $s ) {
                    foreach ( $s['a_faire'] as $t ) {
                        $a_faire[] = "{$s['ref']} : {$t}";
                    }
                }
            }
        }

        return [ 'formations' => $formations, 'modules' => $modules, 'erreurs' => $erreurs, 'a_faire' => $a_faire ];
    }

    /**
     * Lit un module : manifeste, chapitres, sections, fichiers.
     *
     * @return array|null
     */
    private static function analyser_module( $dossier, $nom, array &$erreurs, array &$refs_sections ) {
        $json = self::lire_json( $dossier . '/_module.json', $erreurs, "modules/{$nom}/_module.json" );
        if ( $json === null ) {
            return null;
        }

        $ref   = trim( (string) ( $json['ref'] ?? '' ) );
        $titre = trim( (string) ( $json['titre'] ?? '' ) );
        $lieu  = "modules/{$nom}";

        if ( ! preg_match( self::MOTIF_REF, $ref ) ) {
            $erreurs[] = "{$lieu}/_module.json : « ref » absente ou invalide (lettres, chiffres, tirets).";
            return null;
        }
        if ( $titre === '' ) {
            $erreurs[] = "{$lieu}/_module.json : « titre » est obligatoire.";
            return null;
        }
        $prerequis = $json['prerequis'] ?? [];
        if ( ! is_array( $prerequis ) ) {
            $erreurs[] = "{$lieu}/_module.json : « prerequis » doit être une liste.";
            $prerequis = [];
        }

        $module = [
            'ref'       => $ref,
            'dossier'   => $nom,
            'titre'     => $titre,
            'resume'    => trim( (string) ( $json['resume'] ?? '' ) ),
            'niveau'    => max( 1, min( 20, (int) ( $json['niveau'] ?? 1 ) ) ),
            'seuil'     => max( 0, min( 100, (int) ( $json['seuil'] ?? 80 ) ) ),
            'prerequis' => array_values( array_unique( array_map( 'strval', $prerequis ) ) ),
            'chapitres' => [],
            'fichiers'  => [], // source relative => chemin absolu
        ];

        // Documents téléchargeables : tout le dossier documents/, cité ou non.
        foreach ( self::fichiers( $dossier . '/documents' ) as $f ) {
            $source = 'documents/' . $f;
            $err = NPQ_Fichiers::verifier( $dossier . '/' . $source );
            if ( $err ) {
                $erreurs[] = "{$lieu}/{$source} : {$err}.";
                continue;
            }
            $module['fichiers'][ $source ] = $dossier . '/' . $source;
        }

        $chapitres = self::numerotes( self::sous_dossiers( $dossier ), $erreurs, $lieu, 'chapitre' );
        if ( empty( $chapitres ) ) {
            $erreurs[] = "{$lieu} : aucun chapitre (dossier numéroté, ex. 01-introduction).";
        }

        foreach ( $chapitres as $num => $nom_chap ) {
            $dchap  = $dossier . '/' . $nom_chap;
            $meta   = file_exists( $dchap . '/_chapitre.json' )
                    ? self::lire_json( $dchap . '/_chapitre.json', $erreurs, "{$lieu}/{$nom_chap}/_chapitre.json" )
                    : [];
            $titre_chap = trim( (string) ( $meta['titre'] ?? '' ) );
            if ( $titre_chap === '' ) {
                $titre_chap = self::titre_depuis_nom( $nom_chap );
            }

            $chapitre = [
                'ref'      => sprintf( '%s-C%02d', $ref, $num ),
                'titre'    => $titre_chap,
                'position' => $num,
                'sections' => [],
            ];

            $fichiers_md = array_filter( self::fichiers( $dchap ), static function ( $f ) {
                return strtolower( pathinfo( $f, PATHINFO_EXTENSION ) ) === 'md';
            } );
            $sections = self::numerotes( $fichiers_md, $erreurs, "{$lieu}/{$nom_chap}", 'section' );
            if ( empty( $sections ) ) {
                $erreurs[] = "{$lieu}/{$nom_chap} : aucune section (fichier .md numéroté, ex. 01-pourquoi.md).";
            }

            foreach ( $sections as $pos => $fichier ) {
                $section = self::analyser_section(
                    $dchap . '/' . $fichier, "{$lieu}/{$nom_chap}/{$fichier}",
                    $dossier, $module['fichiers'], $erreurs
                );
                if ( ! $section ) {
                    continue;
                }
                if ( isset( $refs_sections[ $section['ref'] ] ) ) {
                    $erreurs[] = "{$lieu}/{$nom_chap}/{$fichier} : la référence « {$section['ref']} » est déjà utilisée par {$refs_sections[ $section['ref'] ]}.";
                    continue;
                }
                $refs_sections[ $section['ref'] ] = "{$lieu}/{$nom_chap}/{$fichier}";
                $section['position'] = $pos;
                $chapitre['sections'][] = $section;
            }

            $module['chapitres'][] = $chapitre;
        }

        return $module;
    }

    /**
     * Lit une section Markdown : en-tête, puis conversion du texte.
     *
     * Les fichiers cités (images, documents) sont cherchés d'abord à côté de
     * la section, puis à la racine du module ; ils ne doivent pas sortir du
     * dossier du module. Ils sont notés dans $fichiers, et le HTML les
     * désigne provisoirement par « npq-source:chemin ».
     */
    private static function analyser_section( $chemin, $lieu, $dossier_module, array &$fichiers, array &$erreurs ) {
        $texte = file_get_contents( $chemin );
        if ( $texte === false ) {
            $erreurs[] = "{$lieu} : lecture impossible.";
            return null;
        }
        $texte = preg_replace( '/^\xEF\xBB\xBF/', '', $texte ); // BOM

        list( $entete, $corps ) = self::entete( $texte );

        $ref = trim( (string) ( $entete['ref'] ?? '' ) );
        if ( ! preg_match( self::MOTIF_REF, $ref ) ) {
            $erreurs[] = "{$lieu} : « ref » absente ou invalide dans l'en-tête. Elle identifie la section d'un import à l'autre ; sans elle, la progression des apprenants serait perdue au moindre renommage.";
            return null;
        }

        // Titre : en-tête, ou à défaut le premier titre « # » du texte.
        $titre = trim( (string) ( $entete['titre'] ?? '' ) );
        if ( $titre === '' && preg_match( '/^#\s+(.+)$/m', $corps, $m ) ) {
            $titre = trim( $m[1] );
            $corps = preg_replace( '/^#\s+.+\n?/m', '', $corps, 1 );
        }
        if ( $titre === '' ) {
            $erreurs[] = "{$lieu} : titre absent (« titre: » dans l'en-tête, ou une ligne « # Titre »).";
            return null;
        }

        $validation = strtolower( trim( (string) ( $entete['validation'] ?? 'lu' ) ) );
        if ( ! in_array( $validation, self::VALIDATIONS, true ) ) {
            $erreurs[] = "{$lieu} : « validation » doit valoir " . implode( ', ', self::VALIDATIONS ) . '.';
            $validation = 'lu';
        }

        $clauses = $entete['clauses'] ?? [];
        if ( is_string( $clauses ) ) {
            $clauses = $clauses === '' ? [] : [ $clauses ];
        }

        $dossier_section = dirname( $chemin );
        $racine_module   = realpath( $dossier_module );

        $resolveur = static function ( $url, $nature ) use ( $dossier_section, $dossier_module, $racine_module, &$fichiers ) {
            $url = preg_replace( '/[?#].*$/', '', $url );
            foreach ( [ $dossier_section, $dossier_module ] as $base ) {
                $absolu = realpath( $base . '/' . $url );
                if ( ! $absolu || ! is_file( $absolu ) ) {
                    continue;
                }
                // Le fichier doit rester DANS le dossier du module.
                if ( strpos( $absolu, $racine_module . DIRECTORY_SEPARATOR ) !== 0 ) {
                    return null;
                }
                if ( NPQ_Fichiers::verifier( $absolu ) ) {
                    return null;
                }
                $ext = strtolower( pathinfo( $absolu, PATHINFO_EXTENSION ) );
                if ( $nature === 'image' && NPQ_Fichiers::TYPES[ $ext ][1] !== 'image' ) {
                    return null;
                }
                $source = str_replace( DIRECTORY_SEPARATOR, '/', substr( $absolu, strlen( $racine_module ) + 1 ) );
                $fichiers[ $source ] = $absolu;
                return self::SOURCE . rawurlencode( $source );
            }
            return null;
        };

        $md   = new NPQ_Markdown( $resolveur );
        $html = $md->convertir( $corps );
        foreach ( $md->erreurs() as $e ) {
            $erreurs[] = "{$lieu} : {$e}";
        }

        return [
            'ref'        => $ref,
            'titre'      => $titre,
            'validation' => $validation,
            'clauses'    => array_values( array_map( 'strval', (array) $clauses ) ),
            'html'       => $html,
            'a_faire'    => $md->a_faire(),
        ];
    }

    /**
     * Sépare l'en-tête (entre deux lignes « --- ») du texte.
     *
     * Format volontairement simple, une clé par ligne :
     *   ref: GOUV-02-01-01
     *   titre: Pourquoi une politique ?
     *   clauses: ["27001 §5.2", "27002 5.1"]
     *
     * Une valeur entre crochets est lue comme une liste JSON.
     *
     * @return array [ array $entete, string $corps ]
     */
    public static function entete( $texte ) {
        $texte = str_replace( [ "\r\n", "\r" ], "\n", $texte );
        if ( ! preg_match( '/^---\n(.*?)\n---\n?(.*)$/s', $texte, $m ) ) {
            return [ [], $texte ];
        }
        $entete = [];
        foreach ( explode( "\n", $m[1] ) as $ligne ) {
            if ( ! preg_match( '/^\s*([A-Za-z_]+)\s*:\s*(.*?)\s*$/u', $ligne, $kv ) ) {
                continue;
            }
            $valeur = $kv[2];
            if ( strpos( $valeur, '[' ) === 0 ) {
                $liste  = json_decode( $valeur, true );
                $valeur = is_array( $liste ) ? $liste : [];
            } elseif ( preg_match( '/^(["\'])(.*)\1$/u', $valeur, $q ) ) {
                $valeur = $q[2];
            }
            $entete[ strtolower( $kv[1] ) ] = $valeur;
        }
        return [ $entete, $m[2] ];
    }

    /**
     * Recherche d'un cycle dans le graphe des prérequis (parcours en
     * profondeur, trois couleurs).
     *
     * @return string[]|null Le cycle, du premier module au retour sur lui.
     */
    private static function cycle( array $modules ) {
        $couleur = [];
        $pile    = [];

        $visiter = function ( $ref ) use ( &$visiter, &$couleur, &$pile, $modules ) {
            $couleur[ $ref ] = 1;
            $pile[] = $ref;
            foreach ( $modules[ $ref ]['prerequis'] as $pre ) {
                if ( ! isset( $modules[ $pre ] ) ) {
                    continue;
                }
                $c = $couleur[ $pre ] ?? 0;
                if ( $c === 1 ) {
                    $debut = array_search( $pre, $pile, true );
                    return array_merge( array_slice( $pile, $debut ), [ $pre ] );
                }
                if ( $c === 0 ) {
                    $trouve = $visiter( $pre );
                    if ( $trouve ) {
                        return $trouve;
                    }
                }
            }
            array_pop( $pile );
            $couleur[ $ref ] = 2;
            return null;
        };

        foreach ( array_keys( $modules ) as $ref ) {
            if ( ( $couleur[ $ref ] ?? 0 ) === 0 ) {
                $trouve = $visiter( $ref );
                if ( $trouve ) {
                    return $trouve;
                }
            }
        }
        return null;
    }

    /* =====================================================================
     * ÉCRITURE (WordPress)
     * ===================================================================== */

    /**
     * Analyse puis, si tout est valide, écrit en base.
     *
     * @param string|null $racine Dossier à importer (défaut : formations/).
     * @return array [ 'ok' => bool, 'lignes' => [ [ statut, fichier, message ], … ] ]
     */
    public static function importer( $racine = null ) {
        $analyse = self::analyser( $racine );

        if ( ! empty( $analyse['erreurs'] ) ) {
            $lignes = [];
            foreach ( $analyse['erreurs'] as $e ) {
                $lignes[] = [ 'statut' => 'erreur', 'fichier' => 'formations/', 'message' => $e ];
            }
            $lignes[] = [ 'statut' => 'erreur', 'fichier' => 'formations/', 'message' => 'Import annulé : rien n\'a été modifié.' ];
            return [ 'ok' => false, 'lignes' => $lignes ];
        }

        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;

        // Collision avec une certification d'examen du même code : refus
        // avant toute écriture.
        foreach ( $analyse['formations'] as $f ) {
            $type = $wpdb->get_var( $wpdb->prepare(
                "SELECT type FROM {$p}certification WHERE code = %s", $f['code']
            ) );
            if ( $type !== null && $type !== 'formation' ) {
                return [ 'ok' => false, 'lignes' => [ [
                    'statut'  => 'erreur',
                    'fichier' => "formations/{$f['dossier']}",
                    'message' => "Le code {$f['code']} est déjà celui d'une certification d'examen. Choisissez un autre code. Import annulé.",
                ] ] ];
            }
        }

        $lignes = [];
        $wpdb->query( 'START TRANSACTION' );

        try {
            // --- Modules, chapitres, sections ---
            $ids_modules = [];
            foreach ( $analyse['modules'] as $ref => $m ) {
                $mid = self::ecrire_module( $m );
                $ids_modules[ $ref ] = $mid;
                $nb = array_sum( array_map( static function ( $c ) { return count( $c['sections'] ); }, $m['chapitres'] ) );
                $nb_a_faire = 0;
                foreach ( $m['chapitres'] as $c ) {
                    foreach ( $c['sections'] as $s ) {
                        $nb_a_faire += count( $s['a_faire'] );
                    }
                }
                $lignes[] = [
                    'statut'  => 'ok',
                    'fichier' => "modules/{$m['dossier']}",
                    'message' => sprintf( '%s — %d chapitre(s), %d section(s), %d fichier(s)%s.',
                        $m['titre'], count( $m['chapitres'] ), $nb, count( $m['fichiers'] ),
                        $nb_a_faire ? sprintf( ', %d élément(s) à faire', $nb_a_faire ) : '' ),
                ];
            }

            // Modules disparus des fichiers : archivés.
            $refs = array_keys( $ids_modules );
            if ( $refs ) {
                $place = implode( ',', array_fill( 0, count( $refs ), '%s' ) );
                $wpdb->query( $wpdb->prepare(
                    "UPDATE {$p}module SET statut = 'archive' WHERE ref_externe NOT IN ({$place})",
                    $refs
                ) );
            }

            // --- Prérequis (après coup : tous les modules ont leur id) ---
            foreach ( $analyse['modules'] as $ref => $m ) {
                $mid = $ids_modules[ $ref ];
                $wpdb->delete( "{$p}module_prerequis", [ 'module_id' => $mid ] );
                foreach ( $m['prerequis'] as $pre ) {
                    $wpdb->insert( "{$p}module_prerequis", [
                        'module_id'    => $mid,
                        'prerequis_id' => $ids_modules[ $pre ],
                    ] );
                }
            }

            // --- Formations ---
            foreach ( $analyse['formations'] as $f ) {
                $cid = (int) $wpdb->get_var( $wpdb->prepare(
                    "SELECT id FROM {$p}certification WHERE code = %s", $f['code']
                ) );
                $donnees = [
                    'nom'       => $f['nom'],
                    'resume'    => $f['resume'],
                    'deblocage' => $f['deblocage'],
                    'type'      => 'formation',
                ];
                if ( $cid ) {
                    $wpdb->update( "{$p}certification", $donnees, [ 'id' => $cid ] );
                } else {
                    // actif = 0 : une formation n'est jamais la certification
                    // de travail de l'administration.
                    $wpdb->insert( "{$p}certification", $donnees + [ 'code' => $f['code'], 'actif' => 0 ] );
                    $cid = (int) $wpdb->insert_id;
                }

                $wpdb->delete( "{$p}formation_module", [ 'certification_id' => $cid ] );
                foreach ( $f['modules'] as $pos => $ref ) {
                    $wpdb->insert( "{$p}formation_module", [
                        'certification_id' => $cid,
                        'module_id'        => $ids_modules[ $ref ],
                        'position'         => $pos + 1,
                    ] );
                }
                $lignes[] = [
                    'statut'  => 'ok',
                    'fichier' => "formations/{$f['dossier']}",
                    'message' => sprintf( 'Formation %s « %s » — %d module(s).', $f['code'], $f['nom'], count( $f['modules'] ) ),
                ];
            }

            if ( $wpdb->last_error ) {
                throw new RuntimeException( $wpdb->last_error );
            }
            $wpdb->query( 'COMMIT' );
        } catch ( Exception $e ) {
            $wpdb->query( 'ROLLBACK' );
            return [ 'ok' => false, 'lignes' => [ [
                'statut'  => 'erreur',
                'fichier' => 'formations/',
                'message' => 'Erreur pendant l\'écriture, import annulé : ' . $e->getMessage(),
            ] ] ];
        }

        NPQ_Certification::vider_cache();
        return [ 'ok' => true, 'lignes' => $lignes ];
    }

    /**
     * Écrit un module et son contenu. Renvoie son id.
     *
     * @throws RuntimeException Si un fichier ne peut pas être enregistré.
     */
    private static function ecrire_module( array $m ) {
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;

        $mid = (int) $wpdb->get_var( $wpdb->prepare(
            "SELECT id FROM {$p}module WHERE ref_externe = %s", $m['ref']
        ) );
        $donnees = [
            'titre'  => $m['titre'],
            'resume' => $m['resume'],
            'niveau' => $m['niveau'],
            'seuil'  => $m['seuil'],
            'statut' => 'publie',
        ];
        if ( $mid ) {
            $wpdb->update( "{$p}module", $donnees, [ 'id' => $mid ] );
        } else {
            $wpdb->insert( "{$p}module", $donnees + [ 'ref_externe' => $m['ref'] ] );
            $mid = (int) $wpdb->insert_id;
        }

        // Fichiers : copie dans le stockage privé, clé stable par source.
        $cles = [];
        foreach ( $m['fichiers'] as $source => $absolu ) {
            $cle = NPQ_Fichiers::enregistrer( $mid, $source, $absolu );
            if ( is_wp_error( $cle ) ) {
                throw new RuntimeException( $cle->get_error_message() );
            }
            $cles[ $source ] = $cle;
        }

        // Le HTML est filtré une dernière fois par la liste blanche de
        // WordPress, avec notre schéma interne en plus des protocoles admis.
        $protocoles = array_merge( wp_allowed_protocols(), [ 'npq-fichier' ] );

        $refs_chapitres = [];
        $refs_sections  = [];
        foreach ( $m['chapitres'] as $c ) {
            $chid = (int) $wpdb->get_var( $wpdb->prepare(
                "SELECT id FROM {$p}chapitre WHERE ref_externe = %s", $c['ref']
            ) );
            $dc = [ 'module_id' => $mid, 'titre' => $c['titre'], 'position' => $c['position'], 'statut' => 'publie' ];
            if ( $chid ) {
                $wpdb->update( "{$p}chapitre", $dc, [ 'id' => $chid ] );
            } else {
                $wpdb->insert( "{$p}chapitre", $dc + [ 'ref_externe' => $c['ref'] ] );
                $chid = (int) $wpdb->insert_id;
            }
            $refs_chapitres[] = $c['ref'];

            foreach ( $c['sections'] as $s ) {
                $html = preg_replace_callback(
                    '#' . preg_quote( self::SOURCE, '#' ) . '([^"\s<>]+)#',
                    static function ( $x ) use ( $cles ) {
                        $source = rawurldecode( $x[1] );
                        return isset( $cles[ $source ] ) ? NPQ_Fichiers::SCHEMA . $cles[ $source ] : '#';
                    },
                    $s['html']
                );
                $html = wp_kses( $html, 'post', $protocoles );

                $sid = (int) $wpdb->get_var( $wpdb->prepare(
                    "SELECT id FROM {$p}section WHERE ref_externe = %s", $s['ref']
                ) );
                $ds = [
                    'chapitre_id' => $chid,
                    'titre'       => $s['titre'],
                    'contenu'     => $html,
                    'validation'  => $s['validation'],
                    'clauses'     => wp_json_encode( $s['clauses'] ),
                    'position'    => $s['position'],
                    'statut'      => 'publie',
                    'date_maj'    => current_time( 'mysql' ),
                ];
                if ( $sid ) {
                    $wpdb->update( "{$p}section", $ds, [ 'id' => $sid ] );
                } else {
                    $wpdb->insert( "{$p}section", $ds + [ 'ref_externe' => $s['ref'] ] );
                }
                $refs_sections[] = $s['ref'];
            }
        }

        // Chapitres et sections disparus des fichiers : archivés. Les sections
        // archivées sont celles qui étaient rattachées à un chapitre de ce
        // module ; une section déplacée vers un autre module garde sa ligne,
        // réaffectée plus haut par sa référence.
        self::archiver_absents( "{$p}chapitre", 'module_id = ' . $mid, $refs_chapitres );
        self::archiver_absents(
            "{$p}section",
            "chapitre_id IN ( SELECT id FROM {$p}chapitre WHERE module_id = {$mid} )",
            $refs_sections
        );

        return $mid;
    }

    /** Archive les lignes d'un périmètre dont la référence n'est plus dans les fichiers. */
    private static function archiver_absents( $table, $perimetre, array $refs ) {
        global $wpdb;
        if ( empty( $refs ) ) {
            $wpdb->query( "UPDATE {$table} SET statut = 'archive' WHERE {$perimetre}" );
            return;
        }
        $place = implode( ',', array_fill( 0, count( $refs ), '%s' ) );
        $wpdb->query( $wpdb->prepare(
            "UPDATE {$table} SET statut = 'archive' WHERE {$perimetre} AND ref_externe NOT IN ({$place})",
            $refs
        ) );
    }

    /* =====================================================================
     * DÉCLENCHEURS
     * ===================================================================== */

    /** Bouton « Importer » de la page d'administration. */
    public static function traiter_import() {
        if ( ! current_user_can( 'manage_options' ) ) {
            wp_die( 'Accès refusé.' );
        }
        check_admin_referer( 'npq_importer_formations', 'npq_nonce' );

        $resultat = self::importer();
        set_transient( self::TRANSIENT_RAPPORT, $resultat, 300 );
        wp_safe_redirect( admin_url( 'admin.php?page=normaprep-formations' ) );
        exit;
    }

    /**
     * wp normaprep importer-formations [--verifier] [--dossier=<chemin>]
     *
     * --verifier : analyse seulement, rien n'est écrit.
     * --dossier  : autre dossier que formations/ (ex. formations/_exemple).
     */
    public static function commande_cli( $args, $options ) {
        $racine = ! empty( $options['dossier'] ) ? $options['dossier'] : null;
        if ( ! empty( $options['verifier'] ) ) {
            $analyse = self::analyser( $racine );
            foreach ( $analyse['erreurs'] as $e ) {
                WP_CLI::warning( $e );
            }
            if ( $analyse['erreurs'] ) {
                WP_CLI::error( count( $analyse['erreurs'] ) . ' erreur(s).' );
            }
            WP_CLI::success( sprintf( '%d formation(s), %d module(s), aucune erreur.',
                count( $analyse['formations'] ), count( $analyse['modules'] ) ) );
            return;
        }

        $resultat = self::importer( $racine );
        foreach ( $resultat['lignes'] as $l ) {
            $texte = $l['fichier'] . ' : ' . $l['message'];
            $l['statut'] === 'ok' ? WP_CLI::log( $texte ) : WP_CLI::warning( $texte );
        }
        $resultat['ok'] ? WP_CLI::success( 'Import terminé.' ) : WP_CLI::error( 'Import annulé.' );
    }

    /* =====================================================================
     * OUTILS DE LECTURE
     * ===================================================================== */

    /** Sous-dossiers, hors dossiers cachés et « _ ». Triés. */
    private static function sous_dossiers( $dossier ) {
        if ( ! is_dir( $dossier ) ) {
            return [];
        }
        $liste = [];
        foreach ( scandir( $dossier ) as $e ) {
            if ( $e[0] === '.' || $e[0] === '_' || ! is_dir( $dossier . '/' . $e ) ) {
                continue;
            }
            $liste[] = $e;
        }
        sort( $liste, SORT_NATURAL );
        return $liste;
    }

    /** Fichiers d'un dossier, hors fichiers cachés et « _ ». Triés. */
    private static function fichiers( $dossier ) {
        if ( ! is_dir( $dossier ) ) {
            return [];
        }
        $liste = [];
        foreach ( scandir( $dossier ) as $e ) {
            if ( $e[0] === '.' || $e[0] === '_' || ! is_file( $dossier . '/' . $e ) ) {
                continue;
            }
            $liste[] = $e;
        }
        sort( $liste, SORT_NATURAL );
        return $liste;
    }

    /**
     * Garde les noms numérotés (« 01-intro », « 2_suite.md ») et les indexe
     * par leur numéro. Les dossiers images/ et documents/ sont ignorés en
     * silence ; tout autre nom non numéroté est signalé.
     *
     * @return array numéro => nom
     */
    private static function numerotes( array $noms, array &$erreurs, $lieu, $quoi ) {
        $res = [];
        foreach ( $noms as $nom ) {
            if ( in_array( $nom, [ 'images', 'documents' ], true ) ) {
                continue;
            }
            if ( ! preg_match( '/^(\d{1,3})[-_ ]/', $nom, $m ) ) {
                $erreurs[] = "{$lieu}/{$nom} : ignoré, le nom ne commence pas par un numéro. Préfixez par son rang (01-…), ou par « _ » pour l'écarter volontairement.";
                continue;
            }
            $n = (int) $m[1];
            if ( isset( $res[ $n ] ) ) {
                $erreurs[] = "{$lieu} : deux {$quoi}s portent le numéro {$n} ({$res[ $n ]}, {$nom}).";
                continue;
            }
            $res[ $n ] = $nom;
        }
        ksort( $res );
        return $res;
    }

    /** « 01-role-de-la-politique » -> « Role de la politique ». */
    private static function titre_depuis_nom( $nom ) {
        $t = preg_replace( '/^\d+[-_ ]+/', '', $nom );
        $t = trim( str_replace( [ '-', '_' ], ' ', $t ) );
        return $t === '' ? $nom : mb_strtoupper( mb_substr( $t, 0, 1 ) ) . mb_substr( $t, 1 );
    }

    /**
     * Lit un fichier JSON. Erreur notée et null renvoyé s'il est illisible.
     *
     * @return array|null
     */
    private static function lire_json( $chemin, array &$erreurs, $lieu = null ) {
        $lieu = $lieu ?: basename( dirname( $chemin ) ) . '/' . basename( $chemin );
        if ( ! is_file( $chemin ) ) {
            $erreurs[] = "{$lieu} : fichier manquant.";
            return null;
        }
        $donnees = json_decode( (string) file_get_contents( $chemin ), true );
        if ( ! is_array( $donnees ) ) {
            $erreurs[] = "{$lieu} : JSON illisible (" . json_last_error_msg() . ').';
            return null;
        }
        return $donnees;
    }
}
