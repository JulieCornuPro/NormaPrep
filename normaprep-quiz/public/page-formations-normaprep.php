<?php
/**
 * Template Name: Formations NormaPrep
 *
 * Page « Formations » dans la coquille de l'espace membre.
 *
 * @package NormaPrep_Quiz
 */

if ( ! is_user_logged_in() ) {
    $page_connexion = get_option( 'npq_page_connexion_id' );
    wp_safe_redirect( $page_connexion ? get_permalink( $page_connexion ) : home_url( '/' ) );
    exit;
}

get_header();
?>

<div class="npq-app">
  <div class="shell">

    <?php echo NPQ_Espace::barre_laterale( 'formations' ); ?>

    <main class="main">
      <?php
      // Lecture confortable sur mobile : pas de message « ordinateur
      // nécessaire » ici.
      echo do_shortcode( '[npq_formations]' );
      ?>
    </main>
  </div>
</div>

<?php get_footer(); ?>
