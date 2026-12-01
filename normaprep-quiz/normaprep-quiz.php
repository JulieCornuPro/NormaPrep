<?php
/**
 * Plugin Name:       NormaPrep Quiz
 * Plugin URI:        https://github.com/【votre-compte】/normaprep-quiz
 * Description:       Module d'examens blancs pour la certification ISO/IEC 27001 Lead Implementer : scénarios, questions à choix multiples, composition d'examens par thèmes, correction détaillée et suivi de progression.
 * Version:           2.49.0
 * Requires at least: 6.0
 * Requires PHP:      7.4
 * Author:            NormaPrep
 * License:           GPL-2.0-or-later
 * License URI:       https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain:       normaprep-quiz
 */

/* -------------------------------------------------------------------------
 * 1. Garde-fou de sécurité
 * -------------------------------------------------------------------------
 * Empêche l'accès direct au fichier via l'URL. Si WordPress n'est pas chargé,
 * la constante ABSPATH n'existe pas : on arrête tout immédiatement.
 * C'est une protection standard présente en tête de chaque fichier d'un plugin.
 */
if ( ! defined( 'ABSPATH' ) ) {
    exit;
}

/* -------------------------------------------------------------------------
 * 2. Constantes du plugin
 * -------------------------------------------------------------------------
 * Des repères réutilisés partout dans le code, définis une seule fois ici.
 * Modifier une valeur ici la met à jour dans tout le plugin.
 */

// Version courante. IMPORTANT : cette valeur doit rester synchronisée avec
// la ligne « Version: » de l'en-tête ci-dessus.
define( 'NPQ_VERSION', '2.49.0' );

// Chemin absolu vers le dossier du plugin sur le serveur (pour charger des fichiers PHP).
define( 'NPQ_PATH', plugin_dir_path( __FILE__ ) );

// URL vers le dossier du plugin (pour charger des styles CSS ou des scripts JS).
define( 'NPQ_URL', plugin_dir_url( __FILE__ ) );

// Préfixe de nos tables. Combiné au préfixe WordPress, il donnera par exemple
// « wp_npq_scenario ». On récupère le préfixe WordPress dynamiquement plus tard,
// ce qui rend le plugin portable sur n'importe quelle installation.
define( 'NPQ_TABLE_PREFIX', 'npq_' );

/* -------------------------------------------------------------------------
 * 3. Activation du plugin
 * -------------------------------------------------------------------------
 * Le code ci-dessous s'exécute UNE SEULE FOIS, au moment où l'on clique sur
 * « Activer » dans l'administration WordPress. C'est ici que l'on créera les
 * tables de la base de données (à l'étape suivante de notre construction).
 *
 * Pour l'instant, on se contente de charger le fichier d'installation et
 * d'appeler sa fonction. Ce fichier sera créé à la prochaine étape ; la ligne
 * est préparée mais commentée pour ne pas provoquer d'erreur tant que le
 * fichier n'existe pas.
 */
function npq_activation() {
    require_once NPQ_PATH . 'includes/class-npq-installer.php';
    NPQ_Installer::creer_tables();

    require_once NPQ_PATH . 'includes/class-npq-comptes.php';
    NPQ_Comptes::creer_role();

    require_once NPQ_PATH . 'public/class-npq-auth.php';
    NPQ_Auth::creer_pages();

    require_once NPQ_PATH . 'public/class-npq-espace.php';
    NPQ_Espace::creer_page();

    require_once NPQ_PATH . 'public/class-npq-examen.php';
    NPQ_Examen::creer_page();

    require_once NPQ_PATH . 'public/class-npq-profil.php';
    NPQ_Profil::creer_page();

    require_once NPQ_PATH . 'public/class-npq-revision.php';
    NPQ_Revision::creer_page();

    require_once NPQ_PATH . 'public/class-npq-activite.php';
    NPQ_Activite::creer_page();

    require_once NPQ_PATH . 'public/class-npq-flashcards.php';
    NPQ_Flashcards::creer_page();

    require_once NPQ_PATH . 'public/class-npq-contact.php';
    NPQ_Contact::creer_page();

    require_once NPQ_PATH . 'public/class-npq-formations.php';
    NPQ_Formations::creer_page();
}
register_activation_hook( __FILE__, 'npq_activation' );

/* -------------------------------------------------------------------------
 * 4. Désactivation du plugin
 * -------------------------------------------------------------------------
 * S'exécute quand on clique sur « Désactiver ». On NE supprime PAS les tables
 * ici : désactiver n'est pas désinstaller, et on ne veut jamais perdre les
 * données des abonnés par accident. Le nettoyage optionnel (avec le choix que
 * l'on offrira à l'utilisateur) se fera à la désinstallation complète, gérée
 * dans un fichier séparé « uninstall.php » que l'on créera plus tard.
 */
function npq_desactivation() {
    // La purge quotidienne des adresses IP est décrochée : une tâche planifiée
    // que plus rien n'écoute reste inscrite dans WordPress et s'y réveille
    // pour rien, indéfiniment. Une extension désactivée doit cesser
    // d'exister, pas seulement de s'afficher.
    $prochaine = wp_next_scheduled( 'npq_purge_ip_messages' );
    if ( $prochaine ) {
        wp_unschedule_event( $prochaine, 'npq_purge_ip_messages' );
    }
}
register_deactivation_hook( __FILE__, 'npq_desactivation' );

/* -------------------------------------------------------------------------
 * 5. Chargement du plugin
 * -------------------------------------------------------------------------
 * Point de départ du fonctionnement normal (hors activation). Au fil de la
 * construction, on chargera ici les différents dossiers du plugin
 * (database, logic, public, admin). Pour l'instant, l'ossature est en place
 * et prête à accueillir la suite.
 */
function npq_init() {

    require_once NPQ_PATH . 'includes/class-npq-certification.php';

    // Mise à niveau de la base, en deux temps distincts.
    //
    // 1. LE SCHÉMA (structure des tables). Rejoué dès que le TEXTE des
    //    définitions change — l'empreinte en fait foi. dbDelta ne touche pas
    //    aux données : il se contente d'ajouter ce qui manque.
    //
    // 2. LES MIGRATIONS DE DONNÉES. Chacune porte son propre témoin, sous une
    //    clé stable. Elles ne dépendent d'aucun numéro de version.
    //
    // Aucun des deux ne repose plus sur la comparaison npq_db_version /
    // NPQ_VERSION, qui exigeait de ne jamais réutiliser un numéro déjà
    // déployé — et échouait en silence quand on l'oubliait.
    //
    // Le coût du cas courant, « rien à faire », est de deux lectures d'options
    // déjà en cache : on ne touche à la base que s'il y a du travail.
    require_once NPQ_PATH . 'includes/class-npq-installer.php';
    NPQ_Installer::verifier_schema();

    require_once NPQ_PATH . 'includes/class-npq-migrations.php';
    NPQ_Migrations::executer();

    require_once NPQ_PATH . 'includes/class-npq-ponderation.php';

    // Registre des droits d'accès. Rien n'est attribué automatiquement au
    // chargement : la bibliothèque ne se remplit que par un achat, un geste
    // d'administration, ou une migration explicite. L'attribution automatique
    // qui vivait ici donnait un accès permanent à tout nouvel inscrit, et
    // empêchait toute révocation (voir attribuer_a_tous_les_utilisateurs).
    require_once NPQ_PATH . 'includes/class-npq-bibliotheque.php';

    // Logique de composition et de correction (disponible partout).
    require_once NPQ_PATH . 'logic/class-npq-composeur.php';
    require_once NPQ_PATH . 'logic/class-npq-correcteur.php';

    // Gestion des comptes abonnés (rôle, lien WordPress, droits d'accès).
    require_once NPQ_PATH . 'includes/class-npq-comptes.php';
    NPQ_Comptes::init();

    // Vente des accès via WooCommerce. Chargé après les comptes et la
    // bibliothèque, dont il se sert. Le module se désarme tout seul si
    // WooCommerce n'est pas actif : NormaPrep fonctionne sans lui, et
    // désactiver la boutique ne retire aucun droit à personne.
    require_once NPQ_PATH . 'includes/class-npq-woocommerce.php';
    NPQ_WooCommerce::init();

    // Limitation des tentatives (connexion, inscription). Chargée avant
    // l'authentification, qui s'en sert.
    require_once NPQ_PATH . 'includes/class-npq-limitation.php';

    // Inscription, validation d'email et connexion des abonnés (côté public).
    require_once NPQ_PATH . 'public/class-npq-auth.php';
    NPQ_Auth::init();

    // Espace abonné (tableau de bord) et cloisonnement WordPress.
    require_once NPQ_PATH . 'public/class-npq-espace.php';
    NPQ_Espace::init();

    // Déroulé d'examen (réservé aux abonnés actifs).
    require_once NPQ_PATH . 'public/class-npq-examen.php';
    NPQ_Examen::init();

    // Gestion du profil abonné (mot de passe, email, suppression).
    require_once NPQ_PATH . 'public/class-npq-profil.php';
    NPQ_Profil::init();

    // Révisions (entraînement sans chrono, explications immédiates).
    require_once NPQ_PATH . 'public/class-npq-revision.php';
    NPQ_Revision::init();

    // Activité (indicateurs de progression du candidat).
    require_once NPQ_PATH . 'public/class-npq-activite.php';
    NPQ_Activite::init();

    // Flashcards (mémorisation : recto / verso).
    require_once NPQ_PATH . 'public/class-npq-flashcards.php';
    NPQ_Flashcards::init();

    // Formations : contenu (Markdown converti à l'import), fichiers privés,
    // règles d'accès et page apprenant. Les fichiers servis par
    // NPQ_Fichiers passent par le même contrôle d'accès que les pages.
    require_once NPQ_PATH . 'includes/class-npq-markdown.php';
    require_once NPQ_PATH . 'includes/class-npq-fichiers.php';
    require_once NPQ_PATH . 'includes/class-npq-formation.php';
    NPQ_Fichiers::init();
    require_once NPQ_PATH . 'public/class-npq-formations.php';
    NPQ_Formations::init();

    // Import des formations : chargé partout, car la commande WP-CLI
    // (wp normaprep importer-formations) ne passe pas par l'administration.
    require_once NPQ_PATH . 'database/class-npq-importer-formations.php';
    NPQ_Importer_Formations::init();

    // Formulaire de contact. Chargé après la limitation, dont il se sert
    // pour ne pas laisser un robot remplir la table de messages.
    require_once NPQ_PATH . 'public/class-npq-contact.php';
    NPQ_Contact::init();

    // Administration du contenu (état de la banque, couverture PECB).
    if ( is_admin() ) {

        // Le schéma et les migrations ont déjà été traités en tête de
        // npq_init(), avant tout écran : rien à refaire ici.
        require_once NPQ_PATH . 'admin/class-npq-admin.php';
        NPQ_Admin::init();

        require_once NPQ_PATH . 'admin/class-npq-admin-formations.php';
        NPQ_Admin_Formations::init();
    }

    // Chargement de l'import de contenu (uniquement dans l'administration).
    if ( is_admin() ) {
        require_once NPQ_PATH . 'database/class-npq-importer.php';
        require_once NPQ_PATH . 'database/class-npq-exporter.php'; // nouveau
        NPQ_Importer::init();
        NPQ_Exporter::init(); // nouveau
        // … (autres classes admin déjà présentes : NPQ_Admin, formulaires, etc.)
    }
}
add_action( 'plugins_loaded', 'npq_init' );
