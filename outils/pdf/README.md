# Documents NormaPrep en PDF

Génère les documents de la bibliothèque NormaPrep (modèles de politique, procédures, grilles, communications) aux couleurs de la marque, à partir de sources Markdown.

```
npm install
node construire.js                                  # toutes les sources
node construire.js sources/NP-POL-01_politique-securite.md
```

Les PDF sont écrits dans `sortie/` (non versionné). Prérequis : PHP en ligne de commande et Playwright avec Chromium.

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
