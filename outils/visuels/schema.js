/**
 * Petites briques communes aux visuels (chargées par sources/*.html).
 * schema(w, h, () => svg) dessine une image ; animation(w, h, durees, (scene, u) => svg) un GIF.
 */
const C={fond:'#0A0E1A',surface:'#111827',trait:'#2B3850',gris:'#46546F',doux:'#9AA7C0',clair:'#C3CCDE',texte:'#E7ECF5',teal:'#00CFCF',tealFonce:'#0B2B33',encre:'#04191C',orange:'#FF7A50',orangeFonce:'#33190F',ambre:'#E8B84B',ambreFonce:'#2E2612',vert:'#7FD6A4',vertFonce:'#12301F',rouge:'#F02D5C',rougeClair:'#FF7A96',rougeFonce:'#34101C',violet:'#A97BFF',violetClair:'#C9ADFF',violetFonce:'#211A3A'};
const _m=document.createElement('canvas').getContext('2d');
const POLICES={titre:['Rajdhani',700],texte:['Inter',400],fort:['Inter',600],mono:['Inconsolata',700]};
const _pol=(p,t)=>`${POLICES[p][1]} ${t}px ${POLICES[p][0]}`;
/** Coupe un texte pour tenir dans la largeur donnée ; « | » force un retour à la ligne. */
function lignes(txt,l,p='texte',t=17){_m.font=_pol(p,t);const out=[];
  txt.replace(/ ([?!:;»])/g,'\u00a0$1').replace(/« /g,'«\u00a0').split('|').forEach(par=>{let c='';par.trim().split(' ').forEach(m=>{const e=c?c+' '+m:m;if(_m.measureText(e).width>l&&c){out.push(c);c=m;}else c=e;});out.push(c);});return out;}
/** Texte sur plusieurs lignes. y = haut du bloc. */
function txt(x,y,s,o={}){const{l=400,p='texte',t=17,c=C.texte,a='start',i=1.3,op=1}=o;const L=lignes(s,l,p,t);
  return L.map((v,k)=>`<text x="${x}" y="${y+t*.82+k*t*i}" font-family="${POLICES[p][0]}" font-weight="${POLICES[p][1]}" font-size="${t}" fill="${c}" text-anchor="${a}" opacity="${op}" ${p==='mono'?'letter-spacing="1.2"':''}>${v}</text>`).join('');}
const haut=(s,l,p,t,i=1.3)=>(lignes(s,l,p,t).length-1)*t*i+t*.95;
/** Boîte avec un titre et un texte, centrés verticalement. */
function boite(x,y,w,h,titre,texte,o={}){const{f=C.surface,b=C.trait,ct='#fff',c=C.clair,tt=22,t=16.5,a='middle',m=16,tirets=false,bw=2,op=1}=o;
  const l=w-2*m,ht=titre?haut(titre,l,'titre',tt,1.08):0,hx=texte?haut(texte,l,'texte',t):0,e=titre&&texte?8:0;let yy=y+(h-ht-hx-e)/2;const X=a==='middle'?x+w/2:x+m;
  if(ht+hx+e>h-10)console.warn('Texte trop haut : '+(titre||texte));
  let s=`<g opacity="${op}"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" stroke="${b}" stroke-width="${bw}" ${tirets?'stroke-dasharray="7 6"':''}/>`;
  if(titre)s+=txt(X,yy,titre,{l,p:'titre',t:tt,c:ct,a,i:1.08});
  if(texte)s+=txt(X,yy+ht+e,texte,{l,t,c,a});return s+'</g>';}
/** Flèche passant par une suite de points. */
function fleche(pts,o={}){const{c=C.doux,e=2.5,tirets=false,op=1}=o;const[a,b]=pts.slice(-2),d=Math.hypot(b[0]-a[0],b[1]-a[1]),u=[(b[0]-a[0])/d,(b[1]-a[1])/d],q=[b[0]-u[0]*11,b[1]-u[1]*11];
  return `<g opacity="${op}"><polyline points="${[...pts.slice(0,-1),q].map(p=>p.join(',')).join(' ')}" fill="none" stroke="${c}" stroke-width="${e}" ${tirets?'stroke-dasharray="7 6"':''}/><polygon points="${b[0]},${b[1]} ${q[0]-u[1]*6.5},${q[1]+u[0]*6.5} ${q[0]+u[1]*6.5},${q[1]-u[0]*6.5}" fill="${c}"/></g>`;}
const pt=(cx,cy,r,a)=>[cx+r*Math.cos(a*Math.PI/180),cy+r*Math.sin(a*Math.PI/180)];
const arc=(cx,cy,r,a,b,sens=1)=>{const[x,y]=pt(cx,cy,r,a),[X,Y]=pt(cx,cy,r,b);return`M${x} ${y}A${r} ${r} 0 ${Math.abs(b-a)>180?1:0} ${sens} ${X} ${Y}`;};
function pointe(cx,cy,r,b,c){const[x,y]=pt(cx,cy,r,b),t=(b+90)*Math.PI/180,u=[Math.cos(t),Math.sin(t)];return`<polygon points="${x+u[0]*9},${y+u[1]*9} ${x-u[1]*6.5-u[0]*3},${y+u[0]*6.5-u[1]*3} ${x+u[1]*6.5-u[0]*3},${y-u[0]*6.5-u[1]*3}" fill="${c}"/>`;}
const mix=(a,b,t)=>{const h=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16)),A=h(a),B=h(b);return`#${A.map((v,i)=>Math.round(v+(B[i]-v)*t).toString(16).padStart(2,'0')).join('')}`;};
function _svg(w,h){const s=document.createElementNS('http://www.w3.org/2000/svg','svg');s.id='visuel';s.setAttribute('width',w);s.setAttribute('height',h);s.setAttribute('viewBox',`0 0 ${w} ${h}`);document.body.appendChild(s);return s;}
const _polices=()=>Promise.all(Object.keys(POLICES).map(p=>document.fonts.load(_pol(p,20),'Aé')));
function schema(w,h,f){const s=_svg(w,h);window.pret=_polices().then(()=>{s.innerHTML=f();});}
function animation(w,h,durees,f){const s=_svg(w,h);window.scenes=durees;window.dessiner=(k,u)=>{s.innerHTML=f(k,u);};window.pret=_polices().then(()=>dessiner(durees.length-1,1));}
