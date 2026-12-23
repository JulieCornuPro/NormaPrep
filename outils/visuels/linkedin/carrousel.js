/** Exporte un carrousel (une page par carte) en PDF, format accepté par LinkedIn pour les documents. */
const path=require('path'),{chromium}=require('playwright');
(async()=>{const nav=await chromium.launch(),p=await nav.newPage();p.on('pageerror',e=>{console.error(e);process.exitCode=1;});
  for(const f of process.argv.slice(2)){await p.goto('file://'+path.resolve(f));await p.evaluate(()=>window.pret);
    await p.pdf({path:path.join(__dirname,'images',path.basename(f,'.html')+'.pdf'),width:'540px',height:'675px',printBackground:true,preferCSSPageSize:true});}
  await nav.close();})();
