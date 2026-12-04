# Documents NormaPrep (PDF, Word, Excel)

Génère les documents de la bibliothèque NormaPrep (modèles de politique, procédures, grilles, communications) aux couleurs de la marque, à partir de sources Markdown. Chaque source donne un PDF à la charte et une version Word modifiable ; les registres sont produits en Excel par `registres.py`.

```
npm install
node construire.js                                  # toutes les sources
node construire.js sources/NP-POL-01_politique-securite.md
```

```
python3 registres.py sortie                         # registres Excel
```

Les fichiers sont écrits dans `sortie/` (non versionné), puis copiés dans le dossier `documents/` du module concerné. Prérequis : PHP en ligne de commande, Playwright avec Chromium, Pandoc (version Word), Python avec `openpyxl` (registres).

Les styles Word viennent de `reference.docx`, reconstruit au besoin par `reference-docx.py` à partir du document de référence de Pandoc (`pandoc -o defaut.docx --print-default-data-file reference.docx`).

## Écrire une source

Un fichier par document dans `sources/`, nommé `<ref>_<sujet>.md`, avec un en-tête :

```
---
ref: NP-POL-01
type: Modèle de politique · Gouvernance
titre: Politique de sécurité de l'information
version: 1.0
module: GOUV-05
references: ISO 27001 §5.2 · NIS2 art. 21
---
```

Le corps suit la syntaxe des modules de formation (voir `normaprep-quiz/formations/README.md`), avec deux conventions propres aux modèles :

- `[texte entre crochets]` : champ à remplir, surligné en orange ;
- `> texte` : consigne de rédaction, dans un encadré teal, à supprimer par l'utilisateur.

Familles de références : NP-POL (politiques), NP-PRO (procédures), NP-CHK (grilles de contrôle), NP-REG (registres), NP-COM (communications).

La charte (couleurs, polices, mise en page) est dans `charte.css`. Le logotype « norma//prep » et la mention d'usage du pied de page sont dans `construire.js`.

Les sources sont des créations NormaPrep. Les bibliothèques de tiers (par exemple les modèles fournis avec un cours) servent seulement de liste de contrôle : on n'en reprend ni le texte ni la structure.
