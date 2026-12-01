<?php
/**
 * Formations : lecture des données et règles d'accès.
 *
 * Une formation est une ligne de la table certification (type 'formation').
 * Elle regroupe des modules (formation_module) ; un module regroupe des
 * chapitres, qui regroupent des sections. Les modules sont reliés entre eux
 * par des prérequis (module_prerequis) : c'est l'arbre de compétences.
 *
 * ACCÈS
 * -----
 * On a accès à un module si l'on possède, dans sa bibliothèque et non
 * expirée, AU MOINS UNE formation qui le contient. Un module partagé entre
 * deux produits (le socle 27001 des variantes Implementer et Auditor) est
 * donc ouvert par l'un ou l'autre.
 *
 * Les administrateurs voient tout, pour relire le contenu importé.
 *
 * DÉBLOCAGE
 * ---------
 * Mode « conseillé » : tout module acheté est ouvert. Les prérequis non
 * terminés sont signalés, jamais bloquants. Le public est professionnel et
 * souvent expérimenté ; l'arrêter sur un module d'introduction le pousse à
 * l'abandon.
 *
 * ÉTATS D'UN MODULE (lot 1, avant l'évaluation de module)
 * -------------------------------------------------------
 *   a_decouvrir : aucune section terminée
 *   en_cours    : au moins une, pas toutes
 *   termine     : toutes les sections publiées sont terminées
 *
 * @package NormaPrep_Quiz
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class NPQ_Formation {

    const ETAT_A_DECOUVRIR = 'a_decouvrir';
    const ETAT_EN_COURS    = 'en_cours';
    const ETAT_TERMINE     = 'termine';

    /* =====================================================================
     * ACCÈS
     * ===================================================================== */

    /** L'utilisateur connecté relit-il le contenu en administrateur ? */
    public static function est_relecteur() {
        return current_user_can( 'manage_options' );
    }

    /** Id métier de l'utilisateur connecté (0 si aucun). */
    public static function utilisateur_id() {
        $fiche = NPQ_Comptes::fiche_courante();
        return $fiche ? (int) $fiche['id'] : 0;
    }

    /**
     * Formations accessibles à l'utilisateur connecté.
     * Un administrateur les voit toutes.
     *
     * @return array Lignes : id, code, nom, resume, deblocage.
     */
    public static function formations_accessibles() {
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;

        if ( self::est_relecteur() ) {
            return (array) $wpdb->get_results(
                "SELECT id, code, nom, resume, deblocage FROM {$p}certification
                 WHERE type = 'formation' ORDER BY nom ASC",
                ARRAY_A
            );
        }

        $uid = self::utilisateur_id();
        if ( ! $uid ) {
            return [];
        }
        return (array) $wpdb->get_results( $wpdb->prepare(
            "SELECT c.id, c.code, c.nom, c.resume, c.deblocage
             FROM {$p}utilisateur_certification uc
             INNER JOIN {$p}certification c ON c.id = uc.certification_id
             WHERE uc.utilisateur_id = %d
               AND c.type = 'formation'
               AND ( uc.fin_acces IS NULL OR uc.fin_acces >= CURDATE() )
             ORDER BY uc.date_acquisition ASC, c.nom ASC",
            $uid
        ), ARRAY_A );
    }

    /** L'utilisateur connecté a-t-il accès à cette formation ? */
    public static function peut_voir_formation( $formation_id ) {
        foreach ( self::formations_accessibles() as $f ) {
            if ( (int) $f['id'] === (int) $formation_id ) {
                return true;
            }
        }
        return false;
    }

    /**
     * L'utilisateur connecté a-t-il accès à ce module ?
     * Vrai s'il possède au moins une formation qui le contient.
     */
    public static function peut_voir_module( $module_id ) {
        if ( self::est_relecteur() ) {
            return true;
        }
        $uid = self::utilisateur_id();
        if ( ! $uid ) {
            return false;
        }

        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;

        return (int) $wpdb->get_var( $wpdb->prepare(
            "SELECT COUNT(*)
             FROM {$p}formation_module fm
             INNER JOIN {$p}utilisateur_certification uc
                     ON uc.certification_id = fm.certification_id
             INNER JOIN {$p}module m ON m.id = fm.module_id
             WHERE fm.module_id = %d
               AND uc.utilisateur_id = %d
               AND m.statut = 'publie'
               AND ( uc.fin_acces IS NULL OR uc.fin_acces >= CURDATE() )",
            $module_id, $uid
        ) ) > 0;
    }

    /* =====================================================================
     * LECTURE DU CONTENU
     * ===================================================================== */

    /** Ligne d'une formation, ou null. */
    public static function formation( $id ) {
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;
        return $wpdb->get_row( $wpdb->prepare(
            "SELECT id, code, nom, resume, deblocage FROM {$p}certification
             WHERE id = %d AND type = 'formation'",
            $id
        ), ARRAY_A ) ?: null;
    }

    /**
     * Modules d'une formation, dans l'ordre, avec leur nombre de sections.
     *
     * @return array Lignes : id, ref_externe, titre, resume, niveau, seuil, position, nb_sections.
     */
    public static function modules( $formation_id ) {
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;
        return (array) $wpdb->get_results( $wpdb->prepare(
            "SELECT m.id, m.ref_externe, m.titre, m.resume, m.niveau, m.seuil, fm.position,
                    ( SELECT COUNT(*) FROM {$p}section s
                      INNER JOIN {$p}chapitre c ON c.id = s.chapitre_id
                      WHERE c.module_id = m.id AND c.statut = 'publie' AND s.statut = 'publie'
                    ) AS nb_sections
             FROM {$p}formation_module fm
             INNER JOIN {$p}module m ON m.id = fm.module_id
             WHERE fm.certification_id = %d AND m.statut = 'publie'
             ORDER BY m.niveau ASC, fm.position ASC",
            $formation_id
        ), ARRAY_A );
    }

    /** Ligne d'un module publié, ou null. */
    public static function module( $id ) {
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;
        return $wpdb->get_row( $wpdb->prepare(
            "SELECT id, ref_externe, titre, resume, niveau, seuil FROM {$p}module
             WHERE id = %d AND statut = 'publie'",
            $id
        ), ARRAY_A ) ?: null;
    }

    /**
     * Prérequis des modules donnés.
     *
     * @param int[] $module_ids
     * @return array module_id => [ [ id, titre, ref_externe ], … ]
     */
    public static function prerequis( array $module_ids ) {
        $module_ids = array_filter( array_map( 'intval', $module_ids ) );
        if ( empty( $module_ids ) ) {
            return [];
        }
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;
        $in = implode( ',', $module_ids );

        $lignes = (array) $wpdb->get_results(
            "SELECT mp.module_id, m.id, m.titre, m.ref_externe
             FROM {$p}module_prerequis mp
             INNER JOIN {$p}module m ON m.id = mp.prerequis_id
             WHERE mp.module_id IN ({$in}) AND m.statut = 'publie'
             ORDER BY m.niveau ASC, m.titre ASC",
            ARRAY_A
        );

        $par_module = [];
        foreach ( $lignes as $l ) {
            $par_module[ (int) $l['module_id'] ][] = [
                'id'          => (int) $l['id'],
                'titre'       => $l['titre'],
                'ref_externe' => $l['ref_externe'],
            ];
        }
        return $par_module;
    }

    /**
     * Chapitres publiés d'un module, chacun avec ses sections publiées.
     *
     * @return array [ [ id, titre, sections => [ [ id, titre, validation ], … ] ], … ]
     */
    public static function plan( $module_id ) {
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;

        $lignes = (array) $wpdb->get_results( $wpdb->prepare(
            "SELECT c.id AS chapitre_id, c.titre AS chapitre_titre,
                    s.id, s.titre, s.validation
             FROM {$p}chapitre c
             INNER JOIN {$p}section s ON s.chapitre_id = c.id AND s.statut = 'publie'
             WHERE c.module_id = %d AND c.statut = 'publie'
             ORDER BY c.position ASC, s.position ASC",
            $module_id
        ), ARRAY_A );

        $plan = [];
        foreach ( $lignes as $l ) {
            $cid = (int) $l['chapitre_id'];
            if ( ! isset( $plan[ $cid ] ) ) {
                $plan[ $cid ] = [ 'id' => $cid, 'titre' => $l['chapitre_titre'], 'sections' => [] ];
            }
            $plan[ $cid ]['sections'][] = [
                'id'         => (int) $l['id'],
                'titre'      => $l['titre'],
                'validation' => $l['validation'],
            ];
        }
        return array_values( $plan );
    }

    /** Sections du plan, à plat et dans l'ordre de lecture. */
    public static function sections_a_plat( array $plan ) {
        $toutes = [];
        foreach ( $plan as $chap ) {
            foreach ( $chap['sections'] as $s ) {
                $s['chapitre_id']    = $chap['id'];
                $s['chapitre_titre'] = $chap['titre'];
                $toutes[] = $s;
            }
        }
        return $toutes;
    }

    /**
     * Une section publiée, avec son module.
     *
     * @return array|null id, titre, contenu, validation, clauses (array), module_id, chapitre_titre.
     */
    public static function section( $id ) {
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;
        $s = $wpdb->get_row( $wpdb->prepare(
            "SELECT s.id, s.titre, s.contenu, s.validation, s.clauses,
                    c.module_id, c.titre AS chapitre_titre
             FROM {$p}section s
             INNER JOIN {$p}chapitre c ON c.id = s.chapitre_id
             INNER JOIN {$p}module m ON m.id = c.module_id
             WHERE s.id = %d AND s.statut = 'publie' AND c.statut = 'publie' AND m.statut = 'publie'",
            $id
        ), ARRAY_A );
        if ( ! $s ) {
            return null;
        }
        $clauses      = json_decode( (string) $s['clauses'], true );
        $s['clauses'] = is_array( $clauses ) ? $clauses : [];
        return $s;
    }

    /* =====================================================================
     * PROGRESSION
     * ===================================================================== */

    /**
     * Ids des sections terminées par l'utilisateur, parmi celles données.
     *
     * @param int   $uid
     * @param int[] $section_ids
     * @return array<int,true>
     */
    public static function sections_terminees( $uid, array $section_ids ) {
        $section_ids = array_filter( array_map( 'intval', $section_ids ) );
        if ( ! $uid || empty( $section_ids ) ) {
            return [];
        }
        global $wpdb;
        $p  = $wpdb->prefix . NPQ_TABLE_PREFIX;
        $in = implode( ',', $section_ids );
        $ids = $wpdb->get_col( $wpdb->prepare(
            "SELECT section_id FROM {$p}progression_section
             WHERE utilisateur_id = %d AND section_id IN ({$in})",
            $uid
        ) );
        return array_fill_keys( array_map( 'intval', $ids ), true );
    }

    /**
     * Enregistre une section comme terminée. Idempotent.
     *
     * @param int    $uid
     * @param int    $section_id
     * @param string $statut 'lu' (déclaré) ou 'vu' (section sans validation).
     */
    public static function marquer( $uid, $section_id, $statut = 'lu' ) {
        if ( ! $uid || ! $section_id ) {
            return;
        }
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;
        $wpdb->query( $wpdb->prepare(
            "INSERT INTO {$p}progression_section (utilisateur_id, section_id, statut, date_maj)
             VALUES (%d, %d, %s, %s)
             ON DUPLICATE KEY UPDATE statut = VALUES(statut)",
            $uid, $section_id, $statut, current_time( 'mysql' )
        ) );
    }

    /**
     * Avancement de chaque module : sections terminées, total, état.
     *
     * @param int   $uid
     * @param int[] $module_ids
     * @return array module_id => [ faites, total, etat ]
     */
    public static function avancement( $uid, array $module_ids ) {
        $module_ids = array_filter( array_map( 'intval', $module_ids ) );
        $resultat   = [];
        foreach ( $module_ids as $mid ) {
            $resultat[ $mid ] = [ 'faites' => 0, 'total' => 0, 'etat' => self::ETAT_A_DECOUVRIR ];
        }
        if ( empty( $module_ids ) ) {
            return $resultat;
        }

        global $wpdb;
        $p  = $wpdb->prefix . NPQ_TABLE_PREFIX;
        $in = implode( ',', $module_ids );

        $lignes = (array) $wpdb->get_results( $wpdb->prepare(
            "SELECT c.module_id,
                    COUNT(s.id) AS total,
                    SUM( CASE WHEN ps.section_id IS NULL THEN 0 ELSE 1 END ) AS faites
             FROM {$p}chapitre c
             INNER JOIN {$p}section s ON s.chapitre_id = c.id AND s.statut = 'publie'
             LEFT JOIN {$p}progression_section ps
                    ON ps.section_id = s.id AND ps.utilisateur_id = %d
             WHERE c.module_id IN ({$in}) AND c.statut = 'publie'
             GROUP BY c.module_id",
            (int) $uid
        ), ARRAY_A );

        foreach ( $lignes as $l ) {
            $mid    = (int) $l['module_id'];
            $total  = (int) $l['total'];
            $faites = (int) $l['faites'];
            $etat   = self::ETAT_A_DECOUVRIR;
            if ( $total > 0 && $faites >= $total ) {
                $etat = self::ETAT_TERMINE;
            } elseif ( $faites > 0 ) {
                $etat = self::ETAT_EN_COURS;
            }
            $resultat[ $mid ] = [ 'faites' => $faites, 'total' => $total, 'etat' => $etat ];
        }
        return $resultat;
    }

    /**
     * Prochain module conseillé : le premier, dans l'ordre de la formation,
     * qui n'est pas terminé et dont tous les prérequis le sont. À défaut, le
     * premier module non terminé.
     *
     * @param array $modules    Lignes de modules(), dans l'ordre.
     * @param array $avancement Résultat de avancement(), prérequis compris.
     * @param array $prerequis  Résultat de prerequis().
     * @return int Id du module, 0 si tout est terminé.
     */
    public static function prochain_module( array $modules, array $avancement, array $prerequis ) {
        $repli = 0;
        foreach ( $modules as $m ) {
            $mid = (int) $m['id'];
            if ( ( $avancement[ $mid ]['etat'] ?? '' ) === self::ETAT_TERMINE ) {
                continue;
            }
            if ( ! $repli ) {
                $repli = $mid;
            }
            $prets = true;
            foreach ( $prerequis[ $mid ] ?? [] as $pre ) {
                if ( ( $avancement[ $pre['id'] ]['etat'] ?? '' ) !== self::ETAT_TERMINE ) {
                    $prets = false;
                    break;
                }
            }
            if ( $prets ) {
                return $mid;
            }
        }
        return $repli;
    }
}
