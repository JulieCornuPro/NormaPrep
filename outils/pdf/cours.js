/**
 * Exporte des cours complets en PDF, images comprises, pour une lecture hors ligne.
 *
 *   node cours.js                          tous les modules de la formation GOUV-TC
 *   node cours.js GOUV-01 GOUV-05          ces modules
 *   node cours.js --apprenant GOUV-01      sans les encadrés « À faire »
 *   node cours.js --clair GOUV-01          fond blanc, pour imprimer (sombre par défaut)
 *   node cours.js --dossier=/chemin …      autre dossier de sortie (défaut : sortie/cours)
 *
 * Chaque chapitre commence sur une nouvelle page. Figures, encadrés, tableaux,
 * paragraphes et éléments de liste ne sont jamais coupés ; le script le vérifie
 * dans le PDF produit et échoue si un bloc est à cheval sur deux pages. Une animation devient une image de la
 * vue complète, suivie de ses étapes.
 *
 * Prérequis : npm install (polices), PHP, Playwright avec Chromium, Python avec
 * Pillow et pypdf, pdftotext et pdfimages (poppler).
 */
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const ICI = __dirname, FORMATIONS = path.join(ICI, '../../normaprep-quiz/formations'), MODULES = path.join(FORMATIONS, 'modules');
const HAUTEUR_UTILE = (297 - 16 - 18) * 96 / 25.4;
const e = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const args = process.argv.slice(2), apprenant = args.includes('--apprenant'), clair = args.includes('--clair');
const dossier = path.resolve((args.find(a => a.startsWith('--dossier=')) || '').slice(10) || path.join(ICI, 'sortie/cours'));
let refs = args.filter(a => !a.startsWith('--'));
if (!refs.length) refs = JSON.parse(fs.readFileSync(path.join(FORMATIONS, 'GOUV-TC/_formation.json'), 'utf8')).modules;

function preparer(html, tmp) {
  html = html.replace(/ loading="lazy"/g, '');
  // Animation : vue complète, puis planche des étapes.
  html = html.replace(/<figure class="npq-figure"><img src="file:\/\/([^"]+\.gif)"([^>]*)>([\s\S]*?)<\/figure>/g, (_, gif, attrs, legende) => {
    const vues = execFileSync('python3', [path.join(ICI, 'gif_etapes.py'), gif, tmp], { encoding: 'utf8' }).trim().split('\n').map(f => pathToFileURL(f).href);
    const etapes = vues.slice(0, -1).map(v => `<img src="${v}" alt="">`).join('');
    return `<figure class="npq-figure"><img src="${vues[vues.length - 1]}"${attrs}>${legende}</figure>`
      + (etapes ? `<div class="etapes"><p>Les étapes de l'animation, dans l'ordre :</p><div style="--colonnes:${vues.length > 5 ? 3 : vues.length - 1}">${etapes}</div></div>` : '');
  });
  // Les documents joints ne s'ouvrent pas depuis le PDF : on donne leur nom.
  html = html.replace(/<a href="document:([^"]+)"[^>]*>([\s\S]*?)<\/a>/g, (_, nom, t) => `<span class="document">${t} (fichier ${nom})</span>`);
  // Une phrase qui annonce une liste ou un tableau reste avec lui.
  return html.replace(/<p>((?:(?!<\/p>)[\s\S])*:)<\/p>/g, '<p class="garde">$1</p>');
}

function page(m, tmp, pages) {
  const n = m.chapitres.reduce((t, c) => t + c.sections.length, 0);
  const base = pathToFileURL(ICI + '/').href;
  const sommaire = m.chapitres.map((c, i) => `<h3>${i + 1}. ${e(c.titre)}</h3>` + c.sections.map(s =>
    `<a href="#${e(s.ref)}"><span>${e(s.titre)}</span><i></i><b>${pages[s.ref] || ''}</b></a>`).join('')).join('');
  const sections = m.chapitres.map((c, i) => c.sections.map((s, j) =>
    `<section class="section${j ? '' : ' debut'}" id="${e(s.ref)}"><header class="section-tete"><div class="chap">Chapitre ${i + 1} · ${e(c.titre)}</div><h1>${e(s.titre)}</h1>
<div class="refs">${[s.ref, ...(s.clauses || [])].map(e).join(' · ')}</div></header><main class="contenu">${preparer(s.html, tmp)}</main></section>`).join('')).join('');
  const date = new Date().toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' });
  return `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>${e(m.titre)}</title>
<link rel="stylesheet" href="${base}charte.css"><link rel="stylesheet" href="${base}cours.css"></head><body class="${apprenant ? 'apprenant' : ''} ${clair ? '' : 'sombre'}">
<header class="couverture"><div class="marque">norma<b>//</b>prep</div><div class="type">${apprenant ? 'Cours' : 'Cours · copie de relecture'}</div>
<div class="titre-bloc"><h1 class="titre">${e(m.titre)}</h1></div><p class="resume">${e(m.resume || '')}</p>
<div class="puces"><span>${e(m.ref)}</span><span>${n} sections</span><span>${date}</span></div></header>
<nav class="sommaire"><h2>Sommaire</h2>${sommaire}</nav>
${apprenant ? '' : '<p class="note">Les encadrés gris « À faire » sont des notes de travail : les apprenants ne les voient pas.</p>'}
${sections}</body></html>`;
}

(async () => {
  fs.mkdirSync(dossier, { recursive: true });
  const nav = await chromium.launch();
  await Promise.all(refs.map(async ref => {
    const rep = fs.readdirSync(MODULES).find(d => d === ref || d.startsWith(ref + '-'));
    if (!rep) throw new Error('Module introuvable : ' + ref);
    const m = JSON.parse(execFileSync('php', [path.join(ICI, 'cours2json.php'), path.join(MODULES, rep)], { encoding: 'utf8', maxBuffer: 1 << 26, stdio: ['ignore', 'pipe', 'inherit'] }));
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'cours-')), sortie = path.join(dossier, rep + (clair ? '-clair' : '') + '.pdf'), fichier = path.join(tmp, 'cours.html');
    const onglet = await nav.newPage({ viewport: { width: 794, height: 1123 } });
    await onglet.emulateMedia({ media: 'print' });
    const pied = `<div style="width:100%;-webkit-print-color-adjust:exact;font-family:Arial,sans-serif;font-size:7.5px;color:${clair ? '#5B6880' : '#9AA7C0'};padding:0 16mm;display:flex;justify-content:space-between">
<span><b style="color:${clair ? '#0A0E1A' : '#fff'}">norma<span style="color:${clair ? '#007C80' : '#00CFCF'}">//</span>prep</b> · ${e(m.ref)} · ${e(m.titre)}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;
    const pages = {}; let images = 0, total = 0;
    // Deux passes : la première donne les numéros de page du sommaire.
    for (let passe = 0; passe < 2; passe++) {
      fs.writeFileSync(fichier, page(m, tmp, pages));
      await onglet.goto(pathToFileURL(fichier).href);
      const pb = await onglet.evaluate(async max => {
        await document.fonts.ready;
        const r = [...document.images].filter(i => !i.naturalWidth).map(i => 'image illisible : ' + i.src);
        document.querySelectorAll('.npq-image-manquante').forEach(i => r.push(i.textContent));
        document.querySelectorAll('.npq-figure,.etapes,.npq-encadre,.npq-tableau,.contenu li,.contenu pre').forEach(b => {
          if (b.getBoundingClientRect().height > max) r.push('bloc plus haut qu\'une page : ' + b.textContent.trim().slice(0, 60));
          if (b.scrollWidth > b.clientWidth + 1) r.push('bloc trop large : ' + b.textContent.trim().slice(0, 60)); });
        return r; }, HAUTEUR_UTILE);
      if (pb.length) throw new Error(ref + '\n  ' + pb.join('\n  '));
      images = await onglet.evaluate(() => document.images.length);
      // Première passe : un repère minuscule au début et à la fin de chaque bloc, pour vérifier dans le PDF qu'il n'est pas coupé.
      const blocs = passe ? [] : await onglet.evaluate(() => [...document.querySelectorAll(
        '.npq-figure,.etapes,.npq-encadre,.npq-tableau,.contenu li,.contenu p,.section-tete')].filter(b => b.offsetHeight).map((b, i) => {
          const nom = b.textContent.trim().slice(0, 60);
          b.style.position = 'relative';
          for (const [l, bord] of [['QD', 'top'], ['QF', 'bottom']]) {
            const s = document.createElement('span'); s.textContent = `${l}${i}Q`;
            s.style.cssText = `position:absolute;left:0;${bord}:1px;font:2px/2px Arial;letter-spacing:0;color:#808080;white-space:nowrap`; b.appendChild(s);
          }
          return nom; }));
      await onglet.pdf({ path: sortie, printBackground: true, preferCSSPageSize: true, tagged: true, outline: true,
        displayHeaderFooter: true, headerTemplate: '<div></div>', footerTemplate: pied });
      const textes = execFileSync('pdftotext', ['-layout', sortie, '-'], { encoding: 'utf8', maxBuffer: 1 << 26 }).split('\f');
      total = textes.length - 1;
      if (!clair) execFileSync('python3', [path.join(ICI, 'fond.py'), sortie, '0A0E1A']);
      const coupes = blocs.filter((_, i) => { const p = l => textes.findIndex(t => t.includes(`${l}${i}Q`)); return p('QD') < 0 || p('QD') !== p('QF'); });
      if (coupes.length) throw new Error(ref + '\n  ' + coupes.map(c => 'bloc coupé entre deux pages : ' + c).join('\n  '));
      const avant = JSON.stringify(pages);
      m.chapitres.forEach(c => c.sections.forEach(s => { pages[s.ref] = textes.findIndex(t => t.includes(s.ref)) + 1; }));
      if (passe && JSON.stringify(pages) !== avant) throw new Error(ref + ' : sommaire décalé');
    }
    const presentes = execFileSync('pdfimages', ['-list', sortie], { encoding: 'utf8' }).split('\n').filter(l => / image /.test(l)).length;
    if (presentes < images) throw new Error(`${ref} : ${presentes} images dans le PDF sur ${images}`);
    fs.rmSync(tmp, { recursive: true }); await onglet.close();
    console.log(`${sortie} : ${total} pages, ${images} images, ${Math.round(fs.statSync(sortie).size / 1024)} Ko`);
  }));
  await nav.close();
})().catch(err => { console.error(err.message); process.exit(1); });
