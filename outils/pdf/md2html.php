<?php
/**
 * Convertit une source Markdown en HTML avec le convertisseur du plugin
 * (même syntaxe que les modules de formation). Les champs à remplir,
 * écrits [entre crochets], deviennent des pastilles.
 */
define( 'ABSPATH', '/' );
require __DIR__ . '/../../normaprep-quiz/includes/class-npq-markdown.php';

$md   = new NPQ_Markdown();
$html = $md->convertir( stream_get_contents( STDIN ) );
$html = preg_replace( '#<(/?)h1>#', '<$1h2>', $html );
$html = preg_replace( '/\[([^\]<>\n]{1,120})\]/u', '<span class="champ">$1</span>', $html );
foreach ( $md->erreurs() as $e ) {
    fwrite( STDERR, "Avertissement : {$e}\n" );
}
echo $html;
