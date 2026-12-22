<?php
/**
 * Conversion Markdown -> HTML pour le contenu des formations.
 *
 * POURQUOI UN CONVERTISSEUR MAISON
 * --------------------------------
 * Le contenu des formations s'écrit en Markdown, dans des fichiers que l'on
 * peut prévisualiser dans n'importe quel éditeur (Obsidian, Typora, VS Code).
 * Il est converti UNE fois, à l'import ; la base stocke du HTML prêt à servir.
 *
 * Une bibliothèque complète (Parsedown, CommonMark) accepterait du HTML brut
 * dans le texte, et il faudrait la tenir à jour. Ici, on n'a besoin que d'un
 * sous-ensemble connu, et on veut l'inverse : AUCUN HTML brut. Tout le texte
 * est échappé ; seules les constructions ci-dessous produisent des balises.
 *
 * SYNTAXE PRISE EN CHARGE
 * -----------------------
 *   # Titre … #### Titre       -> h2 … h5 (le h1 est le titre de la section)
 *   paragraphes, retour forcé   (deux espaces ou « \ » en fin de ligne)
 *   **gras**  *italique*  ~~barré~~  `code`
 *   [lien](url "titre")  <https://url>
 *   ![texte alternatif](image.png "légende")   seule sur sa ligne -> figure
 *   - liste à puces / 1. liste numérotée, imbriquées par indentation
 *   > citation
 *   ```langage … ```           bloc de code
 *   | tableau | … | + ligne |---|:---:|
 *   ---                        séparateur
 *   :::retenir … :::           encadré (types dans ENCADRES)
 *   :::clause 27001 §5.2 … ::: encadré avec titre libre
 *
 * Les chemins locaux (images, documents) sont confiés à un « résolveur »
 * fourni par l'appelant : l'import s'en sert pour copier le fichier dans le
 * stockage privé et réécrire l'URL.
 *
 * @package NormaPrep_Quiz
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class NPQ_Markdown {

    /**
     * Encadrés reconnus : type => titre par défaut.
     * Le titre peut être remplacé sur la ligne d'ouverture (:::clause 27001 §5.2).
     */
    const ENCADRES = [
        'retenir'   => 'À retenir',
        'attention' => 'Attention',
        'exemple'   => 'Exemple',
        'clause'    => 'Référence normative',
        'definition'=> 'Définition',
        // Travail restant (schéma à dessiner, exemple à ajouter). Affiché
        // seulement aux administrateurs, et listé par l'écran d'import.
        'a-faire'   => 'À faire',
    ];

    /** @var callable|null fn( string $url, string $nature ) : ?string */
    private $resolveur;

    /** @var string[] Avertissements accumulés pendant la conversion. */
    private $erreurs = [];

    /** @var string[] Blocs :::a-faire rencontrés (titre et première ligne). */
    private $a_faire = [];

    /**
     * @param callable|null $resolveur Reçoit chaque URL locale (ni http, ni
     *        mailto, ni ancre) et sa nature ('image' ou 'lien'). Renvoie
     *        l'URL à utiliser, ou null si le fichier est introuvable.
     */
    public function __construct( $resolveur = null ) {
        $this->resolveur = $resolveur;
    }

    /** @return string[] */
    public function erreurs() {
        return $this->erreurs;
    }

    /** @return string[] */
    public function a_faire() {
        return $this->a_faire;
    }

    /**
     * Convertit un texte Markdown en HTML.
     *
     * @param string $texte
     * @return string
     */
    public function convertir( $texte ) {
        $texte  = str_replace( [ "\r\n", "\r" ], "\n", (string) $texte );
        $texte  = str_replace( "\t", '    ', $texte );
        $lignes = explode( "\n", $texte );
        return $this->blocs( $lignes );
    }

    /* =====================================================================
     * BLOCS
     * ===================================================================== */

    /**
     * @param string[] $lignes
     * @return string
     */
    private function blocs( array $lignes ) {
        $html = '';
        $n    = count( $lignes );
        $i    = 0;

        while ( $i < $n ) {
            $ligne = $lignes[ $i ];
            $nette = trim( $ligne );

            if ( $nette === '' ) {
                $i++;
                continue;
            }

            // Bloc de code délimité.
            if ( preg_match( '/^(`{3,}|~{3,})\s*([\w+#.-]*)\s*$/', $nette, $m ) ) {
                $cloture = $m[1];
                $langage = $m[2];
                $code    = [];
                $i++;
                while ( $i < $n && trim( $lignes[ $i ] ) !== $cloture ) {
                    $code[] = $lignes[ $i ];
                    $i++;
                }
                $i++; // ligne de clôture (ou fin du texte)
                $classe = $langage !== '' ? ' class="language-' . $this->e( $langage ) . '"' : '';
                $html  .= '<pre><code' . $classe . '>' . $this->e( implode( "\n", $code ) ) . "</code></pre>\n";
                continue;
            }

            // Encadré :::type [titre] … :::
            if ( preg_match( '/^:::\s*([a-z][a-z-]*)\s*(.*)$/u', $nette, $m ) ) {
                $type  = $m[1];
                $titre = trim( $m[2] );
                $corps = [];
                $i++;
                while ( $i < $n && trim( $lignes[ $i ] ) !== ':::' ) {
                    $corps[] = $lignes[ $i ];
                    $i++;
                }
                $i++;
                if ( ! isset( self::ENCADRES[ $type ] ) ) {
                    $this->erreurs[] = "Encadré inconnu « :::{$type} » (connus : " . implode( ', ', array_keys( self::ENCADRES ) ) . ').';
                    $type = 'retenir';
                }
                if ( $titre === '' ) {
                    $titre = self::ENCADRES[ $type ];
                }
                if ( $type === 'a-faire' ) {
                    $premiere = '';
                    foreach ( $corps as $l ) {
                        if ( trim( $l ) !== '' ) {
                            $premiere = trim( $l );
                            break;
                        }
                    }
                    $this->a_faire[] = trim( $titre . ' : ' . $premiere, ' :' );
                }
                $html .= '<aside class="npq-encadre npq-encadre-' . $type . '">'
                       . '<p class="npq-encadre-titre">' . $this->inline( $titre ) . '</p>'
                       . $this->blocs( $corps )
                       . "</aside>\n";
                continue;
            }

            // Titre.
            if ( preg_match( '/^(#{1,4})\s+(.+?)\s*#*\s*$/u', $nette, $m ) ) {
                $niveau = strlen( $m[1] ) + 1;
                $html  .= "<h{$niveau}>" . $this->inline( $m[2] ) . "</h{$niveau}>\n";
                $i++;
                continue;
            }

            // Séparateur.
            if ( preg_match( '/^(\*\s*){3,}$|^(-\s*){3,}$|^(_\s*){3,}$/', $nette ) ) {
                $html .= "<hr>\n";
                $i++;
                continue;
            }

            // Citation.
            if ( strpos( $nette, '>' ) === 0 ) {
                $corps = [];
                while ( $i < $n && strpos( ltrim( $lignes[ $i ] ), '>' ) === 0 ) {
                    $corps[] = preg_replace( '/^\s*>\s?/', '', $lignes[ $i ] );
                    $i++;
                }
                $html .= '<blockquote>' . $this->blocs( $corps ) . "</blockquote>\n";
                continue;
            }

            // Tableau : une ligne à barres suivie d'une ligne de séparation.
            if ( strpos( $nette, '|' ) !== false && $i + 1 < $n
                 && preg_match( '/^\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?$/', trim( $lignes[ $i + 1 ] ) ) ) {
                $html .= $this->tableau( $lignes, $i );
                continue;
            }

            // Liste.
            if ( $this->marqueur_liste( $ligne ) ) {
                $html .= $this->liste( $lignes, $i );
                continue;
            }

            // Paragraphe : jusqu'à une ligne vide ou le début d'un autre bloc.
            $para = [];
            while ( $i < $n ) {
                $l = $lignes[ $i ];
                $t = trim( $l );
                if ( $t === '' || ( ! empty( $para ) && $this->debute_bloc( $l ) ) ) {
                    break;
                }
                $para[] = $l;
                $i++;
            }
            $html .= $this->paragraphe( $para );
        }

        return $html;
    }

    /** Une ligne ouvre-t-elle un bloc qui interrompt un paragraphe ? */
    private function debute_bloc( $ligne ) {
        $t = trim( $ligne );
        return (bool) preg_match( '/^(#{1,4}\s|`{3,}|~{3,}|:::|>)/', $t )
            || $this->marqueur_liste( $ligne );
    }

    /**
     * Marqueur de liste en tête de ligne.
     *
     * @return array|null [ indentation, 'ul'|'ol', longueur du marqueur avec espace ]
     */
    private function marqueur_liste( $ligne ) {
        if ( preg_match( '/^( *)([-*+])\s+\S/', $ligne, $m ) ) {
            return [ strlen( $m[1] ), 'ul', strlen( $m[1] ) + 2 ];
        }
        if ( preg_match( '/^( *)(\d{1,3})[.)]\s+\S/', $ligne, $m ) ) {
            return [ strlen( $m[1] ), 'ol', strlen( $m[1] ) + strlen( $m[2] ) + 2 ];
        }
        return null;
    }

    /**
     * Liste (et ses sous-listes) à partir de la ligne $i, avancée en sortie.
     */
    private function liste( array $lignes, &$i ) {
        $n        = count( $lignes );
        $premier  = $this->marqueur_liste( $lignes[ $i ] );
        $base     = $premier[0];
        $type     = $premier[1];
        $items    = [];
        $courant  = null;
        $vide     = false;
        $aere     = false; // une ligne vide entre deux éléments : liste « aérée »

        while ( $i < $n ) {
            $ligne = $lignes[ $i ];
            $t     = trim( $ligne );

            if ( $t === '' ) {
                $vide = true;
                $i++;
                continue;
            }

            $m       = $this->marqueur_liste( $ligne );
            $retrait = strlen( $ligne ) - strlen( ltrim( $ligne, ' ' ) );

            if ( $m && $m[0] === $base && $m[1] === $type ) {
                // Nouvel élément au même niveau.
                if ( $courant !== null ) {
                    $items[] = $courant;
                    if ( $vide ) {
                        $aere = true;
                    }
                }
                $courant = [ substr( $ligne, $m[2] ) ];
                $vide    = false;
                $i++;
                continue;
            }

            if ( $courant !== null && $retrait > $base ) {
                // Suite de l'élément (texte ou sous-liste), désindentée.
                if ( $vide ) {
                    $courant[] = '';
                }
                $courant[] = substr( $ligne, min( $retrait, $base + 2 ) );
                $vide      = false;
                $i++;
                continue;
            }

            if ( $courant !== null && ! $vide && ! $m ) {
                // Ligne paresseuse : continuation du texte de l'élément.
                $courant[] = $ligne;
                $i++;
                continue;
            }

            break;
        }
        if ( $courant !== null ) {
            $items[] = $courant;
        }

        $html = "<{$type}>\n";
        foreach ( $items as $item ) {
            $contenu = $this->blocs( $item );
            // Liste serrée : on retire le paragraphe englobant du premier bloc.
            if ( ! $aere ) {
                $contenu = preg_replace( '#^<p>(.*?)</p>\n#s', '$1', $contenu, 1 );
            }
            $html .= '<li>' . rtrim( $contenu ) . "</li>\n";
        }
        return $html . "</{$type}>\n";
    }

    /** Tableau à partir de la ligne $i, avancée en sortie. */
    private function tableau( array $lignes, &$i ) {
        $n         = count( $lignes );
        $entetes   = $this->cellules( $lignes[ $i ] );
        $alignes   = [];
        foreach ( $this->cellules( $lignes[ $i + 1 ] ) as $sep ) {
            $g = ( substr( $sep, 0, 1 ) === ':' );
            $d = ( substr( $sep, -1 ) === ':' );
            $alignes[] = ( $g && $d ) ? 'center' : ( $d ? 'right' : '' );
        }
        $i += 2;

        $attr = function ( $k ) use ( $alignes ) {
            return ! empty( $alignes[ $k ] ) ? ' style="text-align:' . $alignes[ $k ] . '"' : '';
        };

        $html = "<div class=\"npq-tableau\"><table>\n<thead><tr>";
        foreach ( $entetes as $k => $c ) {
            $html .= '<th' . $attr( $k ) . '>' . $this->inline( $c ) . '</th>';
        }
        $html .= "</tr></thead>\n<tbody>\n";

        while ( $i < $n && trim( $lignes[ $i ] ) !== '' && strpos( $lignes[ $i ], '|' ) !== false ) {
            $html .= '<tr>';
            $cells = $this->cellules( $lignes[ $i ] );
            foreach ( $entetes as $k => $_ ) {
                $html .= '<td' . $attr( $k ) . '>' . $this->inline( $cells[ $k ] ?? '' ) . '</td>';
            }
            $html .= "</tr>\n";
            $i++;
        }
        return $html . "</tbody></table></div>\n";
    }

    /** Cellules d'une ligne de tableau (barres échappées « \| » conservées). */
    private function cellules( $ligne ) {
        $ligne = trim( $ligne );
        $ligne = preg_replace( '/^\||\|$/', '', $ligne );
        $parts = preg_split( '/(?<!\\\\)\|/', $ligne );
        return array_map( static function ( $c ) {
            return trim( str_replace( '\\|', '|', $c ) );
        }, $parts );
    }

    /** Paragraphe ; une image seule devient une figure. */
    private function paragraphe( array $lignes ) {
        $texte = trim( implode( "\n", $lignes ) );

        if ( preg_match( '/^!\[([^\]]*)\]\(\s*(\S+?)(?:\s+"([^"]*)")?\s*\)$/u', $texte, $m ) ) {
            $img = $this->image( $m[1], $m[2], '' );
            $leg = isset( $m[3] ) && $m[3] !== '' ? '<figcaption>' . $this->inline( $m[3] ) . '</figcaption>' : '';
            return '<figure class="npq-figure">' . $img . $leg . "</figure>\n";
        }

        $morceaux = [];
        foreach ( $lignes as $k => $l ) {
            $dernier = ( $k === count( $lignes ) - 1 );
            $saut    = ! $dernier && ( preg_match( '/( {2,}|\\\\)$/', $l ) );
            $l       = preg_replace( '/( {2,}|\\\\)$/', '', $l );
            $morceaux[] = $this->inline( trim( $l ) ) . ( $saut ? "<br>\n" : ( $dernier ? '' : "\n" ) );
        }
        return '<p>' . implode( '', $morceaux ) . "</p>\n";
    }

    /* =====================================================================
     * EN LIGNE
     * ===================================================================== */

    /**
     * Mise en forme en ligne. Le texte est échappé ; les fragments produits
     * (code, liens, images) sont mis de côté sous des jetons, pour qu'aucune
     * règle suivante ne les réinterprète.
     */
    private function inline( $texte ) {
        $jetons = [];
        $garder = function ( $html ) use ( &$jetons ) {
            $cle = "\x1A" . count( $jetons ) . "\x1A";
            $jetons[ $cle ] = $html;
            return $cle;
        };

        // Code en ligne (en premier : son contenu reste littéral).
        $texte = preg_replace_callback( '/(`+)(.+?)\1/s', function ( $m ) use ( $garder ) {
            return $garder( '<code>' . $this->e( trim( $m[2] ) ) . '</code>' );
        }, $texte );

        // Échappements \* \_ \` etc.
        $texte = preg_replace_callback( '/\\\\([\\\\`*_{}\[\]()#+\-.!|~>])/', function ( $m ) use ( $garder ) {
            return $garder( $this->e( $m[1] ) );
        }, $texte );

        // Images.
        $texte = preg_replace_callback( '/!\[([^\]]*)\]\(\s*(\S+?)(?:\s+"([^"]*)")?\s*\)/u', function ( $m ) use ( $garder ) {
            return $garder( $this->image( $m[1], $m[2], $m[3] ?? '' ) );
        }, $texte );

        // Liens.
        $texte = preg_replace_callback( '/\[([^\]]+)\]\(\s*(\S+?)(?:\s+"([^"]*)")?\s*\)/u', function ( $m ) use ( $garder ) {
            return $garder( $this->lien( $m[1], $m[2], $m[3] ?? '' ) );
        }, $texte );

        // Liens automatiques <https://…>.
        $texte = preg_replace_callback( '/<(https?:\/\/[^\s>]+)>/', function ( $m ) use ( $garder ) {
            return $garder( $this->lien( $this->e( $m[1] ), $m[1], '', true ) );
        }, $texte );

        // Espaces insécables : « ? », « : » ou « » » ne passent jamais seuls à la ligne.
        $texte = preg_replace( '/ (?=[?!:;»%€](?![\w:]))|(?<=«) /u', "\xC2\xA0", $texte ) ?? $texte;

        $texte = $this->e( $texte );

        $texte = preg_replace( '/\*\*(?=\S)(.+?)(?<=\S)\*\*/s', '<strong>$1</strong>', $texte );
        $texte = preg_replace( '/(?<![\w])__(?=\S)(.+?)(?<=\S)__(?![\w])/su', '<strong>$1</strong>', $texte );
        $texte = preg_replace( '/\*(?=\S)(.+?)(?<=\S)\*/s', '<em>$1</em>', $texte );
        $texte = preg_replace( '/(?<![\w])_(?=\S)(.+?)(?<=\S)_(?![\w])/su', '<em>$1</em>', $texte );
        $texte = preg_replace( '/~~(?=\S)(.+?)(?<=\S)~~/s', '<del>$1</del>', $texte );

        // Les jetons peuvent en contenir d'autres (un lien dont le texte porte
        // du code) : on remplace jusqu'à stabilité.
        for ( $k = 0; $k < 5 && strpos( $texte, "\x1A" ) !== false; $k++ ) {
            $texte = strtr( $texte, $jetons );
        }
        return $texte;
    }

    /** Balise <img>. */
    private function image( $alt, $url, $titre ) {
        $src = $this->url( $url, 'image' );
        if ( $src === null ) {
            return '<span class="npq-image-manquante">[image manquante : ' . $this->e( $url ) . ']</span>';
        }
        $t = $titre !== '' ? ' title="' . $this->e( $titre ) . '"' : '';
        return '<img src="' . $this->e( $src ) . '" alt="' . $this->e( $alt ) . '"' . $t . ' loading="lazy">';
    }

    /**
     * Balise <a>. Le texte du lien est lui-même mis en forme, sauf s'il est
     * déjà échappé (lien automatique).
     */
    private function lien( $texte, $url, $titre, $texte_pret = false ) {
        $href = $this->url( $url, 'lien' );
        $txt  = $texte_pret ? $texte : $this->inline( $texte );
        if ( $href === null ) {
            return $txt;
        }
        $attrs = ' href="' . $this->e( $href ) . '"';
        if ( $titre !== '' ) {
            $attrs .= ' title="' . $this->e( $titre ) . '"';
        }
        if ( preg_match( '#^https?://#i', $url ) ) {
            $attrs .= ' target="_blank" rel="noopener noreferrer"';
        }
        return '<a' . $attrs . '>' . $txt . '</a>';
    }

    /**
     * Filtre une URL. Externe (http, https, mailto) ou ancre : conservée.
     * Locale : confiée au résolveur. Tout autre schéma (javascript:, data:…)
     * est refusé.
     *
     * @return string|null
     */
    private function url( $url, $nature ) {
        $url = trim( $url, '<> ' );

        if ( preg_match( '#^(https?:|mailto:)#i', $url ) || strpos( $url, '#' ) === 0 ) {
            return $url;
        }
        if ( preg_match( '#^[a-z][a-z0-9+.-]*:#i', $url ) || strpos( $url, '//' ) === 0 ) {
            $this->erreurs[] = "Adresse refusée : « {$url} ».";
            return null;
        }
        if ( ! $this->resolveur ) {
            return $url;
        }
        $resolue = call_user_func( $this->resolveur, rawurldecode( $url ), $nature );
        if ( $resolue === null ) {
            $this->erreurs[] = ( $nature === 'image' ? 'Image introuvable ou refusée' : 'Fichier introuvable ou refusé' ) . " : « {$url} ».";
        }
        return $resolue;
    }

    /** Échappement HTML. */
    private function e( $texte ) {
        return htmlspecialchars( (string) $texte, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8' );
    }
}
