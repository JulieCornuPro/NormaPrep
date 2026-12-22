/**
 * Génère les PDF NormaPrep à partir des sources Markdown.
 *
 *   npm install            (une fois : polices)
 *   node construire.js                       toutes les sources
 *   node construire.js sources/NP-POL-01_…   une source précise
 *
 * Chaque source commence par un en-tête (ref, type, titre, version,
 * module, references). Le corps suit la syntaxe des modules de formation ;
 * les champs à remplir s'écrivent [entre crochets], les consignes de
 * rédaction en citation (> …). Chaque source produit un PDF à la charte
 * et une version Word modifiable (styles de reference.docx), dans sortie/.
 *
 * Prérequis : PHP en ligne de commande (pour le convertisseur Markdown du
 * plugin), Playwright avec Chromium, et Pandoc pour la version Word.
 */
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const ICI = __dirname;
const MENTION = "Modèle réservé aux abonnés NormaPrep, adaptable pour un usage interne";
const echapper = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const MARQUE = 'norma<b>//</b>prep';

function lire(source) {
  const brut = fs.readFileSync(source, 'utf8').replace(/\r\n?/g, '\n');
  const m = brut.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if (!m) throw new Error(`${source} : en-tête --- manquant`);
  const meta = {};
  for (const l of m[1].split('\n')) {
    const kv = l.match(/^\s*([a-z_]+)\s*:\s*(.*?)\s*$/i);
    if (kv) meta[kv[1].toLowerCase()] = kv[2].replace(/^(["'])(.*)\1$/, '$2');
  }
  for (const cle of ['ref', 'titre', 'type', 'version']) {
    if (!meta[cle]) throw new Error(`${source} : « ${cle} » manquant dans l'en-tête`);
  }
  return { meta, corps: m[2] };
}

function page({ meta, corps }) {
  const html = execFileSync('php', [path.join(ICI, 'md2html.php')], { input: corps, encoding: 'utf8', stdio: ['pipe', 'pipe', 'inherit'] });
  const puces = [meta.ref, `Version ${meta.version}`, meta.module && `Module ${meta.module}`, meta.references]
    .filter(Boolean).map(p => `<span>${echapper(p)}</span>`).join('');
  return `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>${echapper(meta.titre)}</title>
<link rel="stylesheet" href="charte.css"></head><body>
<header class="couverture"><div class="marque">${MARQUE}</div>
<div class="type">${echapper(meta.type)}</div><h1 class="titre">${echapper(meta.titre)}</h1>
<div class="puces">${puces}</div></header>
<main class="contenu">${html}</main></body></html>`;
}

const ENCADRES = { retenir: 'À retenir', attention: 'Attention', exemple: 'Exemple', clause: 'Référence normative', definition: 'Définition' };

/** Version Word : mêmes sources, encadrés traduits pour Pandoc, blocs « à faire » retirés. */
function word({ meta, corps }, sortie) {
  const lignes = corps.split('\n');
  const res = [];
  let dans = null;
  for (const l of lignes) {
    const ouv = l.trim().match(/^:::\s*([a-z][a-z-]*)\s*(.*)$/);
    if (!dans && ouv) {
      dans = ouv[1];
      if (dans !== 'a-faire') res.push('::: {.encadre}', '**' + (ouv[2] || ENCADRES[dans] || dans) + '**', '');
      continue;
    }
    if (dans && l.trim() === ':::') {
      if (dans !== 'a-faire') res.push(':::');
      dans = null;
      continue;
    }
    if (dans !== 'a-faire') res.push(l);
  }
  const entete = `norma//prep · ${meta.ref} · version ${meta.version}` + (meta.module ? ` · module ${meta.module}` : '');
  execFileSync('pandoc', ['-f', 'markdown-auto_identifiers', '-t', 'docx',
    '--reference-doc', path.join(ICI, 'reference.docx'), '-o', sortie,
    '--metadata', 'title=' + meta.titre, '--metadata', 'subtitle=' + meta.type, '--metadata', 'date=' + entete],
    // Sans locale UTF-8, Pandoc lit les arguments en ASCII et abîme les accents du titre.
    { input: res.map(l => l.replace(/(?<=\S) (?=[?!:;»%€](?![\p{L}\d:]))|(?<=«) /gu, '\u00A0')).join('\n'), stdio: ['pipe', 'inherit', 'inherit'], env: { ...process.env, LANG: 'C.UTF-8', LC_ALL: 'C.UTF-8' } });
}

(async () => {
  const sources = process.argv.slice(2).length
    ? process.argv.slice(2)
    : fs.readdirSync(path.join(ICI, 'sources')).filter(f => f.endsWith('.md')).map(f => path.join(ICI, 'sources', f));
  fs.mkdirSync(path.join(ICI, 'sortie'), { recursive: true });

  const navigateur = await chromium.launch();
  for (const source of sources) {
    const doc = lire(source);
    const temporaire = path.join(ICI, `.${doc.meta.ref}.html`);
    fs.writeFileSync(temporaire, page(doc));
    const onglet = await navigateur.newPage();
    await onglet.goto('file://' + temporaire);
    await onglet.evaluate(() => document.fonts.ready);
    const pied = `<div style="width:100%;font-family:Arial,sans-serif;font-size:7.5px;color:#5B6880;padding:0 16mm;display:flex;justify-content:space-between;gap:8mm">
      <span><b style="color:#0A0E1A">norma<span style="color:#007C80">//</span>prep</b> · ${echapper(doc.meta.ref)} · ${echapper(doc.meta.titre)} · v${echapper(doc.meta.version)} · ${MENTION}</span>
      <span style="white-space:nowrap"><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;
    const sortie = path.join(ICI, 'sortie', path.basename(source, '.md') + '.pdf');
    await onglet.pdf({ path: sortie, printBackground: true, preferCSSPageSize: true,
      displayHeaderFooter: true, headerTemplate: '<div></div>', footerTemplate: pied });
    await onglet.close();
    fs.unlinkSync(temporaire);
    console.log('PDF : ' + path.relative(ICI, sortie));
    const sortieWord = sortie.replace(/\.pdf$/, '.docx');
    word(doc, sortieWord);
    console.log('Word : ' + path.relative(ICI, sortieWord));
  }
  await navigateur.close();
})().catch(e => { console.error(e.message); process.exit(1); });
