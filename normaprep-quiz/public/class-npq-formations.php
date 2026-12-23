<?php
/**
 * Formations — côté apprenant.
 *
 * Une seule page WordPress (« Formations »), quatre vues selon l'URL :
 *
 *   (rien)                     liste des formations de l'apprenant
 *   ?formation=ID              l'arbre des modules d'une formation
 *   ?formation=ID&module=ID    le plan d'un module (chapitres, sections, documents)
 *   ?formation=ID&section=ID   la lecture d'une section
 *
 * L'état vit dans l'URL, comme sur les autres pages de l'espace : la page se
 * partage, se met en favori, et le bouton « précédent » fonctionne.
 *
 * Le paramètre « formation » donne le CONTEXTE (fil d'Ariane, arbre de
 * retour) : un module peut appartenir à plusieurs formations. L'ACCÈS, lui,
 * est vérifié sur le module lui-même (NPQ_Formation::peut_voir_module).
 *
 * @package NormaPrep_Quiz
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class NPQ_Formations {

    const OPT_PAGE = 'npq_page_formations_id';

    public static function init() {
        add_shortcode( 'npq_formations', [ __CLASS__, 'rendu' ] );
        add_action( 'wp_enqueue_scripts', [ __CLASS__, 'charger_ressources' ] );
        // Avant tout affichage : enregistre « J'ai lu » puis redirige.
        add_action( 'template_redirect', [ __CLASS__, 'traiter_formulaire' ] );
    }

    /** Crée la page « Formations » à l'activation. */
    public static function creer_page() {
        $page_id = get_option( self::OPT_PAGE );
        if ( $page_id && get_post( $page_id ) ) {
            return;
        }
        $page_id = wp_insert_post( [
            'post_title'   => 'Formations',
            'post_name'    => 'formations',
            'post_content' => '[npq_formations]',
            'post_status'  => 'publish',
            'post_type'    => 'page',
        ] );
        if ( $page_id && ! is_wp_error( $page_id ) ) {
            update_option( self::OPT_PAGE, $page_id );
        }
    }

    /** Sommes-nous sur la page Formations ? */
    public static function sur_la_page() {
        $page_id = get_option( self::OPT_PAGE );
        return $page_id && is_page( $page_id );
    }

    public static function charger_ressources() {
        if ( ! self::sur_la_page() ) {
            return;
        }
        wp_enqueue_style( 'npq-formations', NPQ_URL . 'assets/npq-formations.css', [ 'npq-espace' ], NPQ_VERSION );
        wp_enqueue_script( 'npq-formations', NPQ_URL . 'assets/npq-formations.js', [], NPQ_VERSION, true );
    }

    /** URL de la page, avec paramètres. */
    public static function url( array $params = [] ) {
        $page_id = get_option( self::OPT_PAGE );
        $base    = $page_id ? get_permalink( $page_id ) : home_url( '/' );
        return $params ? add_query_arg( array_map( 'intval', $params ), $base ) : $base;
    }

    /**
     * L'apprenant a-t-il au moins une formation ? Sert à afficher l'entrée
     * « Formations » de la barre latérale sans encombrer celle des clients
     * qui n'en ont pas.
     */
    public static function a_des_formations() {
        return ! empty( NPQ_Formation::formations_accessibles() );
    }

    /* =====================================================================
     * ENREGISTREMENT « J'AI LU »
     * ===================================================================== */

    public static function traiter_formulaire() {
        if ( ! self::sur_la_page() || ( $_SERVER['REQUEST_METHOD'] ?? '' ) !== 'POST'
             || empty( $_POST['npq_section_lue'] ) ) {
            return;
        }

        $section_id   = (int) $_POST['npq_section_lue'];
        $formation_id = (int) ( $_POST['npq_formation'] ?? 0 );

        if ( ! isset( $_POST['npq_nonce'] )
             || ! wp_verify_nonce( $_POST['npq_nonce'], 'npq_section_lue_' . $section_id ) ) {
            wp_safe_redirect( self::url( [ 'formation' => $formation_id, 'section' => $section_id ] ) );
            exit;
        }

        $section = NPQ_Formation::section( $section_id );
        if ( ! $section || ! NPQ_Formation::peut_voir_module( (int) $section['module_id'] ) ) {
            wp_safe_redirect( self::url() );
            exit;
        }

        NPQ_Formation::marquer( NPQ_Formation::utilisateur_id(), $section_id, 'lu' );

        // On enchaîne sur la section suivante du module, ou on revient au plan.
        $suivante = self::voisines( (int) $section['module_id'], $section_id )['suivante'];
        $cible    = $suivante
            ? self::url( [ 'formation' => $formation_id, 'section' => $suivante['id'] ] )
            : self::url( [ 'formation' => $formation_id, 'module' => (int) $section['module_id'], 'termine' => 1 ] );

        wp_safe_redirect( $cible );
        exit;
    }

    /* =====================================================================
     * AIGUILLAGE
     * ===================================================================== */

    public static function rendu() {
        if ( ! is_user_logged_in() ) {
            return '<p class="empty">Connectez-vous pour accéder à vos formations.</p>';
        }

        $formations = NPQ_Formation::formations_accessibles();
        if ( empty( $formations ) ) {
            return self::vue_aucune();
        }

        $formation_id = isset( $_GET['formation'] ) ? (int) $_GET['formation'] : 0;
        $module_id    = isset( $_GET['module'] ) ? (int) $_GET['module'] : 0;
        $section_id   = isset( $_GET['section'] ) ? (int) $_GET['section'] : 0;

        // Formation de contexte : celle demandée si elle est accessible,
        // sinon la première. Une seule formation : on y va directement.
        $formation = null;
        foreach ( $formations as $f ) {
            if ( (int) $f['id'] === $formation_id ) {
                $formation = $f;
            }
        }
        if ( ! $formation && ( $module_id || $section_id || count( $formations ) === 1 ) ) {
            $formation = $formations[0];
        }

        ob_start();
        echo '<div class="npq-formations">';
        if ( $section_id ) {
            self::vue_section( $formation, $section_id );
        } elseif ( $module_id ) {
            self::vue_module( $formation, $module_id );
        } elseif ( $formation ) {
            self::vue_formation( $formation, count( $formations ) > 1 );
        } else {
            self::vue_liste( $formations );
        }
        echo '</div>';
        return ob_get_clean();
    }

    /* =====================================================================
     * VUES
     * ===================================================================== */

    private static function vue_aucune() {
        return '<div class="npq-formations"><h2>Formations</h2>'
             . '<p class="empty">Vous ne suivez encore aucune formation. '
             . '<a href="' . esc_url( NPQ_Comptes::url_offres() ) . '">Découvrir les formations</a>.</p></div>';
    }

    /** Liste des formations de l'apprenant. */
    private static function vue_liste( array $formations ) {
        $uid = NPQ_Formation::utilisateur_id();
        ?>
        <h2>Mes formations</h2>
        <div class="npq-fo-cartes">
            <?php foreach ( $formations as $f ) :
                $modules = NPQ_Formation::modules( (int) $f['id'] );
                $av      = NPQ_Formation::avancement( $uid, wp_list_pluck( $modules, 'id' ) );
                $pct     = self::pourcentage( $av );
            ?>
                <a class="npq-fo-carte" href="<?php echo esc_url( self::url( [ 'formation' => $f['id'] ] ) ); ?>">
                    <span class="npq-fo-carte-titre"><?php echo esc_html( $f['nom'] ); ?></span>
                    <?php if ( $f['resume'] ) : ?>
                        <span class="npq-fo-carte-resume"><?php echo esc_html( $f['resume'] ); ?></span>
                    <?php endif; ?>
                    <?php echo self::barre( $pct, count( $modules ) . ' module(s)' ); ?>
                </a>
            <?php endforeach; ?>
        </div>
        <?php
    }

    /** L'arbre des modules d'une formation. */
    private static function vue_formation( array $formation, $plusieurs ) {
        $fid      = (int) $formation['id'];
        $uid      = NPQ_Formation::utilisateur_id();
        $modules  = NPQ_Formation::modules( $fid );
        $ids      = wp_list_pluck( $modules, 'id' );
        $prereqs  = NPQ_Formation::prerequis( $ids );

        // L'avancement couvre aussi les prérequis venus d'autres formations.
        $tous_ids = $ids;
        foreach ( $prereqs as $liste ) {
            foreach ( $liste as $pre ) {
                $tous_ids[] = $pre['id'];
            }
        }
        $av       = NPQ_Formation::avancement( $uid, array_unique( $tous_ids ) );
        $prochain = NPQ_Formation::prochain_module( $modules, $av, $prereqs );
        $dans_formation = array_fill_keys( array_map( 'intval', $ids ), true );

        // Regroupement par niveau : une ligne de l'arbre par niveau.
        $niveaux = [];
        foreach ( $modules as $m ) {
            $niveaux[ (int) $m['niveau'] ][] = $m;
        }
        ksort( $niveaux );

        $av_formation = array_intersect_key( $av, $dans_formation );
        ?>
        <?php if ( $plusieurs ) : ?>
            <p class="npq-fo-ariane"><a href="<?php echo esc_url( self::url() ); ?>">Mes formations</a></p>
        <?php endif; ?>
        <h2><?php echo esc_html( $formation['nom'] ); ?></h2>
        <?php if ( $formation['resume'] ) : ?>
            <p class="npq-fo-intro"><?php echo esc_html( $formation['resume'] ); ?></p>
        <?php endif; ?>
        <?php echo self::barre( self::pourcentage( $av_formation ), 'progression' ); ?>

        <?php if ( $prochain ) :
            $m = self::trouver( $modules, $prochain );
        ?>
            <div class="npq-fo-prochain">
                <span class="npq-fo-etiquette">Prochain module conseillé</span>
                <strong><?php echo esc_html( $m['titre'] ); ?></strong>
                <a class="npq-btn" href="<?php echo esc_url( self::url( [ 'formation' => $fid, 'module' => $prochain ] ) ); ?>">
                    <?php echo $av[ $prochain ]['faites'] ? 'Reprendre' : 'Commencer'; ?>
                </a>
            </div>
        <?php elseif ( $modules ) : ?>
            <div class="npq-fo-prochain npq-fo-fini">
                <strong>Tous les modules de cette formation sont terminés.</strong>
            </div>
        <?php endif; ?>

        <div class="npq-fo-arbre" id="npq-fo-arbre">
            <svg class="npq-fo-liens" aria-hidden="true"></svg>
            <?php foreach ( $niveaux as $niveau => $liste ) : ?>
                <div class="npq-fo-niveau">
                    <span class="npq-fo-niveau-num mono"><?php echo $niveau ? 'Niveau ' . (int) $niveau : 'Pour commencer'; ?></span>
                    <div class="npq-fo-niveau-modules">
                        <?php foreach ( $liste as $m ) :
                            $mid  = (int) $m['id'];
                            $a    = $av[ $mid ];
                            $pres = $prereqs[ $mid ] ?? [];
                            $manquants = array_filter( $pres, static function ( $p ) use ( $av ) {
                                return ( $av[ $p['id'] ]['etat'] ?? '' ) !== NPQ_Formation::ETAT_TERMINE;
                            } );
                            $internes = array_filter( $pres, static function ( $p ) use ( $dans_formation ) {
                                return isset( $dans_formation[ $p['id'] ] );
                            } );
                            $classes = 'npq-fo-noeud etat-' . $a['etat'] . ( $mid === $prochain ? ' est-prochain' : '' );
                        ?>
                            <a class="<?php echo esc_attr( $classes ); ?>"
                               id="npq-noeud-<?php echo $mid; ?>"
                               data-prerequis="<?php echo esc_attr( implode( ' ', wp_list_pluck( $internes, 'id' ) ) ); ?>"
                               href="<?php echo esc_url( self::url( [ 'formation' => $fid, 'module' => $mid ] ) ); ?>">
                                <span class="npq-fo-noeud-etat mono"><?php echo esc_html( self::libelle_etat( $a ) ); ?></span>
                                <span class="npq-fo-noeud-titre"><?php echo esc_html( $m['titre'] ); ?></span>
                                <?php if ( $m['resume'] ) : ?>
                                    <span class="npq-fo-noeud-resume"><?php echo esc_html( $m['resume'] ); ?></span>
                                <?php endif; ?>
                                <?php if ( $manquants ) : ?>
                                    <span class="npq-fo-noeud-pre">
                                        Prérequis conseillé<?php echo count( $manquants ) > 1 ? 's' : ''; ?> :
                                        <?php echo esc_html( implode( ', ', wp_list_pluck( $manquants, 'titre' ) ) ); ?>
                                    </span>
                                <?php endif; ?>
                                <span class="npq-fo-noeud-jauge"><span style="width:<?php echo (int) self::pourcentage( [ $a ] ); ?>%"></span></span>
                            </a>
                        <?php endforeach; ?>
                    </div>
                </div>
            <?php endforeach; ?>
        </div>
        <?php
    }

    /** Le plan d'un module. */
    private static function vue_module( $formation, $module_id ) {
        $module = NPQ_Formation::module( $module_id );
        if ( ! $module || ! NPQ_Formation::peut_voir_module( $module_id ) ) {
            echo '<p class="empty">Ce module n\'existe pas ou ne fait pas partie de vos formations.</p>';
            return;
        }

        $fid      = $formation ? (int) $formation['id'] : 0;
        $uid      = NPQ_Formation::utilisateur_id();
        $plan     = NPQ_Formation::plan( $module_id );
        $sections = NPQ_Formation::sections_a_plat( $plan );
        $faites   = NPQ_Formation::sections_terminees( $uid, wp_list_pluck( $sections, 'id' ) );
        $prereqs  = NPQ_Formation::prerequis( [ $module_id ] )[ $module_id ] ?? [];
        $av_pre   = NPQ_Formation::avancement( $uid, wp_list_pluck( $prereqs, 'id' ) );
        $docs     = NPQ_Fichiers::documents_du_module( $module_id );

        // Première section non terminée : là où « Reprendre » emmène.
        $reprise = null;
        foreach ( $sections as $s ) {
            if ( empty( $faites[ $s['id'] ] ) ) {
                $reprise = $s;
                break;
            }
        }
        $manquants = array_filter( $prereqs, static function ( $p ) use ( $av_pre ) {
            return ( $av_pre[ $p['id'] ]['etat'] ?? '' ) !== NPQ_Formation::ETAT_TERMINE;
        } );

        self::ariane( $formation );
        ?>
        <h2><?php echo esc_html( $module['titre'] ); ?></h2>
        <?php if ( $module['resume'] ) : ?>
            <p class="npq-fo-intro"><?php echo esc_html( $module['resume'] ); ?></p>
        <?php endif; ?>

        <?php if ( ! empty( $_GET['termine'] ) && ! $reprise ) : ?>
            <div class="npq-fo-bravo">Module terminé : toutes ses sections sont lues.</div>
        <?php endif; ?>

        <?php if ( $manquants ) : ?>
            <div class="npq-fo-avis">
                <strong>Prérequis conseillés.</strong>
                Ce module s'appuie sur des notions vues dans :
                <?php
                $liens = [];
                foreach ( $manquants as $p ) {
                    $liens[] = '<a href="' . esc_url( self::url( [ 'formation' => $fid, 'module' => $p['id'] ] ) ) . '">'
                             . esc_html( $p['titre'] ) . '</a>';
                }
                echo implode( ', ', $liens ); // URL et titres déjà échappés.
                ?>.
                Vous pouvez commencer quand même.
            </div>
        <?php endif; ?>

        <?php echo self::barre( self::pourcentage( [ [ 'faites' => count( $faites ), 'total' => count( $sections ) ] ] ),
            count( $faites ) . ' / ' . count( $sections ) . ' sections' ); ?>

        <?php if ( $reprise ) : ?>
            <p><a class="npq-btn" href="<?php echo esc_url( self::url( [ 'formation' => $fid, 'section' => $reprise['id'] ] ) ); ?>">
                <?php echo $faites ? 'Reprendre' : 'Commencer'; ?>
            </a></p>
        <?php endif; ?>

        <ol class="npq-fo-plan">
            <?php foreach ( $plan as $chap ) : ?>
                <li class="npq-fo-chapitre">
                    <span class="npq-fo-chapitre-titre"><?php echo esc_html( $chap['titre'] ); ?></span>
                    <ol>
                        <?php foreach ( $chap['sections'] as $s ) :
                            $ok = ! empty( $faites[ $s['id'] ] ); ?>
                            <li class="<?php echo $ok ? 'est-faite' : ''; ?>">
                                <span class="npq-fo-coche" aria-hidden="true"><?php echo $ok ? '✓' : ''; ?></span>
                                <a href="<?php echo esc_url( self::url( [ 'formation' => $fid, 'section' => $s['id'] ] ) ); ?>">
                                    <?php echo esc_html( $s['titre'] ); ?>
                                </a>
                                <?php if ( $ok ) : ?><span class="screen-reader-text">(terminée)</span><?php endif; ?>
                            </li>
                        <?php endforeach; ?>
                    </ol>
                </li>
            <?php endforeach; ?>
        </ol>

        <?php if ( $docs ) : ?>
            <h3>Documents du module</h3>
            <ul class="npq-fo-documents">
                <?php foreach ( $docs as $d ) : ?>
                    <li>
                        <a href="<?php echo esc_url( NPQ_Fichiers::url( $d['cle'] ) ); ?>">
                            <?php echo esc_html( $d['nom'] ); ?>
                        </a>
                        <span class="mono"><?php echo esc_html( strtoupper( pathinfo( $d['nom'], PATHINFO_EXTENSION ) ) . ' · ' . NPQ_Fichiers::taille_lisible( $d['taille'] ) ); ?></span>
                    </li>
                <?php endforeach; ?>
            </ul>
        <?php endif; ?>
        <?php
    }

    /** La lecture d'une section. */
    private static function vue_section( $formation, $section_id ) {
        $section = NPQ_Formation::section( $section_id );
        if ( ! $section || ! NPQ_Formation::peut_voir_module( (int) $section['module_id'] ) ) {
            echo '<p class="empty">Cette section n\'existe pas ou ne fait pas partie de vos formations.</p>';
            return;
        }

        $fid    = $formation ? (int) $formation['id'] : 0;
        $mid    = (int) $section['module_id'];
        $module = NPQ_Formation::module( $mid );
        $uid    = NPQ_Formation::utilisateur_id();

        // Une section sans validation est terminée dès qu'on l'ouvre.
        if ( $section['validation'] === 'aucune' && $uid ) {
            NPQ_Formation::marquer( $uid, $section_id, 'vu' );
        }
        $faite = ! empty( NPQ_Formation::sections_terminees( $uid, [ $section_id ] )[ $section_id ] );
        $v     = self::voisines( $mid, $section_id );

        self::ariane( $formation, $module );
        ?>
        <article class="npq-fo-lecture">
            <p class="npq-fo-chapitre-nom mono"><?php echo esc_html( $section['chapitre_titre'] ); ?>
                · <?php echo (int) $v['rang']; ?> / <?php echo (int) $v['total']; ?></p>
            <h2><?php echo esc_html( $section['titre'] ); ?></h2>

            <?php if ( $section['clauses'] ) : ?>
                <p class="npq-fo-clauses">
                    <?php foreach ( $section['clauses'] as $c ) : ?>
                        <span class="mono"><?php echo esc_html( $c ); ?></span>
                    <?php endforeach; ?>
                </p>
            <?php endif; ?>

            <div class="npq-fo-contenu">
                <?php
                // Contenu produit par l'import : Markdown converti, échappé,
                // puis filtré par wp_kses. Seules les URL internes des
                // fichiers restent à réécrire.
                $contenu = NPQ_Fichiers::reecrire( $section['contenu'] );
                // Les blocs « à faire » (schéma à dessiner, exemple à
                // ajouter) ne sont montrés qu'aux relecteurs.
                if ( ! NPQ_Formation::est_relecteur() ) {
                    $contenu = preg_replace( '#<aside class="npq-encadre npq-encadre-a-faire">.*?</aside>\s*#s', '', $contenu );
                }
                echo $contenu;
                ?>
            </div>

            <div class="npq-fo-pied">
                <?php if ( $faite ) : ?>
                    <span class="npq-fo-statut-fait">✓ Section terminée</span>
                <?php elseif ( $uid ) : ?>
                    <form method="post" class="npq-fo-form-lu">
                        <?php wp_nonce_field( 'npq_section_lue_' . $section_id, 'npq_nonce' ); ?>
                        <input type="hidden" name="npq_section_lue" value="<?php echo (int) $section_id; ?>">
                        <input type="hidden" name="npq_formation" value="<?php echo (int) $fid; ?>">
                        <button type="submit" class="npq-btn">J'ai lu cette section</button>
                    </form>
                <?php endif; ?>

                <nav class="npq-fo-nav">
                    <?php if ( $v['precedente'] ) : ?>
                        <a href="<?php echo esc_url( self::url( [ 'formation' => $fid, 'section' => $v['precedente']['id'] ] ) ); ?>">← <?php echo esc_html( $v['precedente']['titre'] ); ?></a>
                    <?php else : ?><span></span><?php endif; ?>
                    <?php if ( $v['suivante'] ) : ?>
                        <a href="<?php echo esc_url( self::url( [ 'formation' => $fid, 'section' => $v['suivante']['id'] ] ) ); ?>"><?php echo esc_html( $v['suivante']['titre'] ); ?> →</a>
                    <?php else : ?>
                        <a href="<?php echo esc_url( self::url( [ 'formation' => $fid, 'module' => $mid ] ) ); ?>">Plan du module →</a>
                    <?php endif; ?>
                </nav>
            </div>
        </article>
        <?php
    }

    /* =====================================================================
     * OUTILS D'AFFICHAGE
     * ===================================================================== */

    /** Fil d'Ariane : formation, puis module. */
    private static function ariane( $formation, $module = null ) {
        $morceaux = [];
        if ( $formation ) {
            $morceaux[] = '<a href="' . esc_url( self::url( [ 'formation' => $formation['id'] ] ) ) . '">'
                        . esc_html( $formation['nom'] ) . '</a>';
        }
        if ( $module ) {
            $morceaux[] = '<a href="' . esc_url( self::url( [ 'formation' => $formation ? $formation['id'] : 0, 'module' => $module['id'] ] ) ) . '">'
                        . esc_html( $module['titre'] ) . '</a>';
        }
        if ( $morceaux ) {
            echo '<p class="npq-fo-ariane">' . implode( ' <span aria-hidden="true">/</span> ', $morceaux ) . '</p>';
        }
    }

    /**
     * Sections précédente et suivante dans le module, rang et total.
     *
     * @return array [ precedente, suivante, rang, total ]
     */
    private static function voisines( $module_id, $section_id ) {
        $toutes = NPQ_Formation::sections_a_plat( NPQ_Formation::plan( $module_id ) );
        $res    = [ 'precedente' => null, 'suivante' => null, 'rang' => 0, 'total' => count( $toutes ) ];
        foreach ( $toutes as $k => $s ) {
            if ( $s['id'] === (int) $section_id ) {
                $res['rang']       = $k + 1;
                $res['precedente'] = $toutes[ $k - 1 ] ?? null;
                $res['suivante']   = $toutes[ $k + 1 ] ?? null;
                break;
            }
        }
        return $res;
    }

    /** Pourcentage de sections terminées sur un ensemble d'avancements. */
    private static function pourcentage( array $avancements ) {
        $faites = 0;
        $total  = 0;
        foreach ( $avancements as $a ) {
            $faites += (int) $a['faites'];
            $total  += (int) $a['total'];
        }
        return $total ? (int) floor( 100 * $faites / $total ) : 0;
    }

    /** Barre de progression. */
    private static function barre( $pct, $legende ) {
        return '<div class="npq-fo-barre"><div class="npq-fo-barre-fond">'
             . '<span style="width:' . (int) $pct . '%"></span></div>'
             . '<span class="npq-fo-barre-txt mono">' . (int) $pct . ' % · ' . esc_html( $legende ) . '</span></div>';
    }

    private static function libelle_etat( array $a ) {
        switch ( $a['etat'] ) {
            case NPQ_Formation::ETAT_TERMINE:
                return 'Terminé';
            case NPQ_Formation::ETAT_EN_COURS:
                return 'En cours · ' . $a['faites'] . '/' . $a['total'];
            default:
                return 'À découvrir';
        }
    }

    private static function trouver( array $modules, $id ) {
        foreach ( $modules as $m ) {
            if ( (int) $m['id'] === (int) $id ) {
                return $m;
            }
        }
        return null;
    }
}
