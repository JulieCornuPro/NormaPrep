<?php
/**
 * Lit un module de formation et le renvoie en JSON, sections converties en
 * HTML par le convertisseur du plugin (le même rendu que dans l'espace membre).
 *
 *   php cours2json.php chemin/du/module
 */
define( 'ABSPATH', '/' );
require __DIR__ . '/../../normaprep-quiz/includes/class-npq-markdown.php';

$racine = realpath( $argv[1] ?? '' );
if ( ! $racine || ! is_file( "$racine/_module.json" ) ) {
    fwrite( STDERR, "Module introuvable\n" );
    exit( 1 );
}
$module = json_decode( file_get_contents( "$racine/_module.json" ), true );
$module['chapitres'] = [];

foreach ( glob( "$racine/*/_chapitre.json" ) as $fc ) {
    $dossier  = dirname( $fc );
    $chapitre = json_decode( file_get_contents( $fc ), true );
    $chapitre['sections'] = [];
    foreach ( glob( "$dossier/*.md" ) as $f ) {
        $brut = str_replace( "\r\n", "\n", file_get_contents( $f ) );
        if ( ! preg_match( '/^---\n(.*?)\n---\n?(.*)$/s', $brut, $m ) ) {
            fwrite( STDERR, "En-tête manquant : $f\n" );
            exit( 1 );
        }
        $s = [ 'clauses' => [] ];
        foreach ( explode( "\n", $m[1] ) as $l ) {
            if ( preg_match( '/^(\w+)\s*:\s*(.*?)\s*$/u', $l, $kv ) ) {
                $v = $kv[2];
                $s[ $kv[1] ] = $v !== '' && ( $v[0] === '[' || $v[0] === '"' ) ? json_decode( $v, true ) : $v;
            }
        }
        $md = new NPQ_Markdown( static function ( $url, $nature ) use ( $dossier, $racine ) {
            foreach ( [ $dossier, $racine ] as $base ) {
                if ( $p = realpath( "$base/$url" ) ) {
                    return $nature === 'image' ? 'file://' . $p : 'document:' . basename( $p );
                }
            }
            return null;
        } );
        $s['html'] = $md->convertir( $m[2] );
        foreach ( $md->erreurs() as $e ) {
            fwrite( STDERR, "ATTENTION $f : $e\n" );
        }
        $chapitre['sections'][] = $s;
    }
    $module['chapitres'][] = $chapitre;
}
echo json_encode( $module, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES );
