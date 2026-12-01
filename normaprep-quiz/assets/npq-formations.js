/**
 * Formations : trace les liens de prérequis entre les modules de l'arbre.
 *
 * Les cartes sont disposées en HTML (une ligne par niveau, retour à la ligne
 * naturel) ; ce script dessine par-dessus, dans un SVG, une courbe de chaque
 * prérequis vers le module qui en dépend. Il recalcule au redimensionnement.
 *
 * Sans JavaScript, l'arbre reste lisible : chaque carte nomme ses prérequis
 * non terminés.
 */
( function () {
    var arbre = document.getElementById( 'npq-fo-arbre' );
    if ( ! arbre ) { return; }
    var svg = arbre.querySelector( '.npq-fo-liens' );
    var NS  = 'http://www.w3.org/2000/svg';

    function tracer() {
        while ( svg.firstChild ) { svg.removeChild( svg.firstChild ); }
        var cadre = arbre.getBoundingClientRect();
        svg.setAttribute( 'width', cadre.width );
        svg.setAttribute( 'height', cadre.height );

        arbre.querySelectorAll( '.npq-fo-noeud[data-prerequis]' ).forEach( function ( noeud ) {
            var ids = ( noeud.getAttribute( 'data-prerequis' ) || '' ).split( ' ' );
            var b = noeud.getBoundingClientRect();
            ids.forEach( function ( id ) {
                if ( ! id ) { return; }
                var source = document.getElementById( 'npq-noeud-' + id );
                if ( ! source ) { return; }
                var a = source.getBoundingClientRect();
                // Un prérequis sur la même ligne (même niveau) : pas de courbe,
                // elle traverserait les cartes.
                if ( a.bottom > b.top ) { return; }
                var x1 = a.left + a.width / 2 - cadre.left;
                var y1 = a.bottom - cadre.top;
                var x2 = b.left + b.width / 2 - cadre.left;
                var y2 = b.top - cadre.top;
                var m  = ( y1 + y2 ) / 2;
                var p  = document.createElementNS( NS, 'path' );
                p.setAttribute( 'd', 'M' + x1 + ' ' + y1 + ' C' + x1 + ' ' + m + ' ' + x2 + ' ' + m + ' ' + x2 + ' ' + y2 );
                var fait = source.classList.contains( 'etat-termine' );
                p.setAttribute( 'class', fait ? 'lien-fait' : 'lien' );
                svg.appendChild( p );
            } );
        } );
    }

    var attente;
    window.addEventListener( 'resize', function () {
        clearTimeout( attente );
        attente = setTimeout( tracer, 120 );
    } );
    // Après chargement des polices : la hauteur des cartes peut changer.
    if ( document.fonts && document.fonts.ready ) {
        document.fonts.ready.then( tracer );
    }
    tracer();
} )();
