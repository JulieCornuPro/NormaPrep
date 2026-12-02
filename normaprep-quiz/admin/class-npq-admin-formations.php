<?php
/**
 * Administration des formations (lot 1) : vérification et import.
 *
 * Le contenu des formations vit dans des fichiers Markdown versionnés
 * (dossier formations/ du plugin) ; ce sont eux qui font foi. Cet écran ne
 * modifie donc aucun texte : il montre ce que contient le dossier, signale
 * les erreurs AVANT l'import, lance l'import, et liste ce qui est en base.
 *
 * Donner accès à une formation se fait comme pour une certification :
 * achat WooCommerce, ou écran « Accès ».
 *
 * @package NormaPrep_Quiz
 */

if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

class NPQ_Admin_Formations {

    public static function init() {
        // Priorité 20 : après les entrées de NPQ_Admin, pour se ranger en fin de menu.
        add_action( 'admin_menu', [ __CLASS__, 'menu' ], 20 );
    }

    public static function menu() {
        add_submenu_page(
            'normaprep-quiz',
            'Formations',
            'Formations',
            'manage_options',
            'normaprep-formations',
            [ __CLASS__, 'page' ]
        );
    }

    public static function page() {
        if ( ! current_user_can( 'manage_options' ) ) {
            return;
        }

        $rapport = get_transient( NPQ_Importer_Formations::TRANSIENT_RAPPORT );
        if ( $rapport ) {
            delete_transient( NPQ_Importer_Formations::TRANSIENT_RAPPORT );
        }

        $analyse  = NPQ_Importer_Formations::analyser();
        $en_base  = self::formations_en_base();
        $page_url = NPQ_Formations::url();
        ?>
        <div class="wrap">
            <h1>Formations</h1>
            <p style="max-width:780px">
                Le contenu des formations s'écrit en Markdown dans le dossier
                <code>formations/</code> du plugin (format décrit dans
                <code>formations/README.md</code>, modèle complet dans
                <code>formations/_exemple/</code>). Les fichiers font foi :
                corrigez-les, puis réimportez. La progression des apprenants est conservée.
            </p>

            <?php if ( $rapport ) : ?>
                <h2>Résultat du dernier import</h2>
                <?php foreach ( $rapport['lignes'] as $l ) : ?>
                    <div class="notice <?php echo $l['statut'] === 'ok' ? 'notice-success' : 'notice-error'; ?>">
                        <p><strong><?php echo esc_html( $l['fichier'] ); ?></strong> — <?php echo esc_html( $l['message'] ); ?></p>
                    </div>
                <?php endforeach; ?>
            <?php endif; ?>

            <h2>Contenu du dossier</h2>
            <?php if ( empty( $analyse['formations'] ) && empty( $analyse['modules'] ) && empty( $analyse['erreurs'] ) ) : ?>
                <p>Aucune formation dans <code>formations/</code> pour l'instant.</p>
            <?php else : ?>
                <table class="widefat striped" style="max-width:900px">
                    <thead><tr><th>Formation</th><th>Code</th><th>Modules</th></tr></thead>
                    <tbody>
                    <?php foreach ( $analyse['formations'] as $f ) : ?>
                        <tr>
                            <td><strong><?php echo esc_html( $f['nom'] ); ?></strong></td>
                            <td><code><?php echo esc_html( $f['code'] ); ?></code></td>
                            <td><?php echo esc_html( implode( ', ', $f['modules'] ) ); ?></td>
                        </tr>
                    <?php endforeach; ?>
                    </tbody>
                </table>
                <p><?php echo (int) count( $analyse['modules'] ); ?> module(s) trouvé(s) dans <code>formations/modules/</code>.</p>

                <?php if ( $analyse['erreurs'] ) : ?>
                    <div class="notice notice-error inline" style="max-width:900px">
                        <p><strong><?php echo count( $analyse['erreurs'] ); ?> erreur(s) : l'import est bloqué tant qu'elles ne sont pas corrigées.</strong></p>
                        <ul style="list-style:disc;margin-left:20px">
                            <?php foreach ( $analyse['erreurs'] as $e ) : ?>
                                <li><?php echo esc_html( $e ); ?></li>
                            <?php endforeach; ?>
                        </ul>
                    </div>
                <?php else : ?>
                    <form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>">
                        <input type="hidden" name="action" value="npq_importer_formations">
                        <?php wp_nonce_field( 'npq_importer_formations', 'npq_nonce' ); ?>
                        <?php submit_button( 'Importer les formations', 'primary', 'submit', false ); ?>
                    </form>
                <?php endif; ?>
            <?php endif; ?>

            <?php if ( ! empty( $analyse['a_faire'] ) ) : ?>
                <h2 style="margin-top:32px">Reste à faire (<?php echo count( $analyse['a_faire'] ); ?>)</h2>
                <p class="description" style="max-width:780px">
                    Blocs <code>:::a-faire</code> trouvés dans les sections. Ils n'apparaissent qu'en aperçu
                    administrateur ; les apprenants ne les voient pas.
                </p>
                <ul style="list-style:disc;margin-left:20px;max-width:900px">
                    <?php foreach ( $analyse['a_faire'] as $t ) : ?>
                        <li><?php echo esc_html( $t ); ?></li>
                    <?php endforeach; ?>
                </ul>
            <?php endif; ?>

            <h2 style="margin-top:32px">Formations en base</h2>
            <?php if ( empty( $en_base ) ) : ?>
                <p>Aucune formation importée.</p>
            <?php else : ?>
                <table class="widefat striped" style="max-width:900px">
                    <thead><tr><th>Formation</th><th>Code</th><th>Modules</th><th>Sections</th><th>Apprenants</th><th></th></tr></thead>
                    <tbody>
                    <?php foreach ( $en_base as $f ) : ?>
                        <tr>
                            <td><strong><?php echo esc_html( $f['nom'] ); ?></strong></td>
                            <td><code><?php echo esc_html( $f['code'] ); ?></code></td>
                            <td><?php echo (int) $f['nb_modules']; ?></td>
                            <td><?php echo (int) $f['nb_sections']; ?></td>
                            <td><?php echo (int) $f['nb_apprenants']; ?></td>
                            <td><a href="<?php echo esc_url( add_query_arg( 'formation', (int) $f['id'], $page_url ) ); ?>" target="_blank">Aperçu</a></td>
                        </tr>
                    <?php endforeach; ?>
                    </tbody>
                </table>
                <p class="description">
                    Pour vendre une formation, rattachez-la à un produit WooCommerce comme une certification.
                    Pour l'ouvrir à quelqu'un sans achat, passez par l'écran « Accès ».
                </p>
            <?php endif; ?>
        </div>
        <?php
    }

    /** Formations en base, avec leurs volumes. */
    private static function formations_en_base() {
        global $wpdb;
        $p = $wpdb->prefix . NPQ_TABLE_PREFIX;
        return (array) $wpdb->get_results(
            "SELECT c.id, c.code, c.nom,
                    ( SELECT COUNT(*) FROM {$p}formation_module fm WHERE fm.certification_id = c.id ) AS nb_modules,
                    ( SELECT COUNT(*) FROM {$p}formation_module fm
                      INNER JOIN {$p}chapitre ch ON ch.module_id = fm.module_id AND ch.statut = 'publie'
                      INNER JOIN {$p}section s ON s.chapitre_id = ch.id AND s.statut = 'publie'
                      WHERE fm.certification_id = c.id ) AS nb_sections,
                    ( SELECT COUNT(*) FROM {$p}utilisateur_certification uc
                      WHERE uc.certification_id = c.id
                        AND ( uc.fin_acces IS NULL OR uc.fin_acces >= CURDATE() ) ) AS nb_apprenants
             FROM {$p}certification c
             WHERE c.type = 'formation'
             ORDER BY c.nom ASC",
            ARRAY_A
        );
    }
}
