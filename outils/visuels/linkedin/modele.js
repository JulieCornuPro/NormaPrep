/**
 * Modèle des visuels LinkedIn « notions à ne plus confondre » (1080 × 1350 px).
 * L'image complète s'affiche d'abord, puis chaque étape s'allume à son tour.
 * publication({titre:[[mot,couleur]…], exemple, etapes, retenir, durees}, (lum, actif) => svg)
 *   lum(i)   : opacité de l'étape i (1 à etapes) ; actif(i) : 0 à 1 quand elle est la dernière allumée.
 */
const L=540,H=675,M=26,ETEINT=.3;
/** Mots séparés par « // », comme dans le logotype ; la taille s'adapte à la largeur. */
function titre(mots,y,max=52){_m.font=_pol('titre',100);const esp=16,sep=_m.measureText('//').width,
  larg=mots.reduce((s,[m])=>s+_m.measureText(m).width,0)+(mots.length-1)*sep,t=Math.min(max,(L-2*M-(mots.length-1)*2*esp)/larg*100);let x=M,s='';
  _m.font=_pol('titre',t);mots.forEach(([m,c],i)=>{if(i){s+=`<text x="${x+esp}" y="${y}" font-family="Rajdhani" font-weight="700" font-size="${t}" fill="${C.gris}">//</text>`;x+=2*esp+_m.measureText('//').width;}
    s+=`<text x="${x}" y="${y}" font-family="Rajdhani" font-weight="700" font-size="${t}" fill="${c}">${m}</text>`;x+=_m.measureText(m).width;});return s;}
/** Cadre à coins marqués ; le contour s'épaissit quand l'étape est active. */
function cadre(x,y,w,h,c,a=0,f=C.surface){const k=14,e=2+1.5*a;return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" stroke="${mix(C.trait,c,.25+.75*a)}" stroke-width="${1.5+a}"/><path d="M${x} ${y+k}V${y}H${x+k}M${x+w-k} ${y+h}H${x+w}V${y+h-k}" fill="none" stroke="${c}" stroke-width="${e+1}"/>`;}
/** Numéro d'étape dans un carré. */
const numero=(x,y,n,c)=>`<rect x="${x}" y="${y}" width="28" height="28" fill="${c}"/><text x="${x+14}" y="${y+21}" text-anchor="middle" font-family="Rajdhani" font-weight="700" font-size="22" fill="${C.encre}">${n}</text>`;
const etape=(op,s)=>`<g opacity="${op}">${s}</g>`;
function publication(o,corps){const n=o.etapes,durees=[1200,...Array(n).fill(o.duree||1500),5000];
  animation(L,H,durees,(k,u)=>{const cible=(i,q)=>q<=0||q>n||i<=q?1:ETEINT,lum=i=>k?cible(i,k-1)+(cible(i,k)-cible(i,k-1))*u:1,actif=i=>k===i?u:k===i+1?1-u:0,fin=k>n?u:k?0:1;
    let s=`<rect width="${L}" height="${H}" fill="${C.fond}"/><rect x="${M}" y="24" width="26" height="4" fill="${C.teal}"/>`+txt(M+36,17,o.serie||'NOTIONS À NE PLUS CONFONDRE',{p:'mono',t:15.5,c:C.doux});
    s+=titre(o.titre,82)+txt(M,100,o.exemple,{t:17,p:'fort',c:C.clair,l:L-2*M,i:1.28})+corps(lum,actif);
    const hr=haut(o.retenir,L-2*M-34,'fort',18.5)+26,y=626-hr;
    s+=etape(k?cible(n+1,k-1)+(cible(n+1,k)-cible(n+1,k-1))*u:1,`<rect x="${M}" y="${y}" width="${L-2*M}" height="${hr}" fill="${C.tealFonce}"/><rect x="${M}" y="${y}" width="5" height="${hr}" fill="${C.teal}"/>`+txt(M+22,y+13,o.retenir,{t:18.5,p:'fort',c:'#fff',l:L-2*M-34}));
    return s+`<text x="${M}" y="655" font-family="Rajdhani" font-weight="700" font-size="22" fill="#fff">norma<tspan fill="${C.teal}">//</tspan>prep</text>`+txt(L-M,641,'Gouvernance de la sécurité',{t:15,c:C.doux,a:'end',l:300});});}
/** Une rangée par notion : [signe, couleur, titre, texte, étiquette]. Signe : lettre, chiffre, 'croix' ou 'coche'. */
function rangees(E,lum,actif,{y=134,h=130,g=10,t=17.5,tt=26}={}){let s='';
  E.forEach(([q,c,ti,d,e],i)=>{const n=i+1,Y=y+i*(h+g),cx=M+37,cy=Y+h/2,X=M+92,l=L-M-X-12;
    const signe=q==='croix'?`<path d="M${cx-15} ${cy-15}l30 30m0-30l-30 30" stroke="${c}" stroke-width="7" fill="none"/>`:q==='coche'?`<path d="M${cx-18} ${cy+1}l12 13 24-28" stroke="${c}" stroke-width="7" fill="none"/>`:`<text x="${cx}" y="${cy+20}" text-anchor="middle" font-family="Rajdhani" font-weight="700" font-size="60" fill="${c}">${q}</text>`;
    const H1=tt*1.12,H2=haut(d,l,'texte',t,1.25),H3=e?24:0;if(H1+H2+H3+16>h)console.warn('Rangée trop pleine : '+ti);const y0=Y+(h-H1-H2-H3-2)/2;
    s+=etape(lum(n),cadre(M,Y,L-2*M,h,c,actif(n))+`<rect x="${M}" y="${Y}" width="74" height="${h}" fill="${c}" opacity=".14"/>`+signe+txt(X,y0,ti,{p:'titre',t:tt,c:'#fff',l})+txt(X,y0+H1+2,d,{t,c:C.clair,l,i:1.25})+(e?txt(X,y0+H1+H2+10,e,{p:'mono',t:15,c,l}):''));});return s;}
