/**
 * Génère les visuels des cours à partir de sources/*.html.
 *
 *   node construire.js                 tous les visuels
 *   node construire.js sources/X.html  un seul
 *
 * Chaque source indique sa destination (data-sortie, dans formations/modules/).
 * Si elle définit window.scenes et window.dessiner(scene, avancement), elle
 * produit un GIF ; sinon un PNG. Le GIF passe trois fois puis s'arrête sur
 * la vue complète, pour ne pas gêner la lecture.
 * Prérequis : npm install dans outils/pdf (polices), Playwright, Python + Pillow.
 */
const fs=require('fs'),os=require('os'),path=require('path'),{execFileSync}=require('child_process'),{chromium}=require('playwright');
const MODULES=path.join(__dirname,'../../normaprep-quiz/formations/modules'),PAS=9;
(async()=>{
  const src=process.argv.length>2?process.argv.slice(2):fs.readdirSync(path.join(__dirname,'sources')).filter(f=>f.endsWith('.html')).map(f=>path.join(__dirname,'sources',f));
  const nav=await chromium.launch(),page=await nav.newPage({deviceScaleFactor:2});
  page.on('console',m=>m.type()==='warning'&&console.log('  ATTENTION',m.text()));page.on('pageerror',e=>{console.error(e);process.exitCode=1;});
  for(const f of src){
    await page.goto('file://'+path.resolve(f));await page.evaluate(async()=>{await document.fonts.ready;await window.pret;});
    const sortie=path.join(MODULES,await page.getAttribute('body','data-sortie'));fs.mkdirSync(path.dirname(sortie),{recursive:true});
    const vue=page.locator('#visuel'),scenes=await page.evaluate(()=>window.scenes||null);
    // Contrôle : aucun texte hors cadre, aucun texte sur un autre.
    for(const a of await page.evaluate(()=>{const S=document.getElementById('visuel').getBoundingClientRect(),T=[...document.querySelectorAll('#visuel text')].filter(t=>!t.querySelector('textPath')).map(t=>[t.textContent,t.getBoundingClientRect()]),r=[];
      T.forEach(([n,b],i)=>{if(b.left<S.left+4||b.right>S.right-4||b.top<S.top||b.bottom>S.bottom)r.push('hors cadre : '+n);T.slice(i+1).forEach(([m,c])=>{if(Math.min(b.right,c.right)-Math.max(b.left,c.left)>2&&Math.min(b.bottom,c.bottom)-Math.max(b.top,c.top)>7)r.push('superposés : '+n+' / '+m);});});return r;}))console.log('  ATTENTION',a);
    if(!scenes){await vue.screenshot({path:sortie});}
    else{
      const dir=fs.mkdtempSync(path.join(os.tmpdir(),'visuel-')),durees=[];let n=0;
      for(let k=0;k<scenes.length;k++)for(let i=1;i<=PAS;i++){
        const x=i/PAS,u=x*x*(3-2*x);await page.evaluate(([k,u])=>dessiner(k,u),[k,u]);
        await vue.screenshot({path:path.join(dir,String(n++).padStart(4,'0')+'.png')});durees.push(i===PAS?scenes[k]:50);}
      execFileSync('python3',[path.join(__dirname,'gif.py'),dir,sortie,durees.join(',')],{stdio:'inherit'});
      fs.rmSync(dir,{recursive:true});
    }
    console.log(path.relative(MODULES,sortie),Math.round(fs.statSync(sortie).size/1024)+' Ko');
  }
  await nav.close();
})().catch(e=>{console.error(e);process.exit(1);});
