---
name: export-cours-pdf
description: Exporte un ou plusieurs cours NormaPrep complets en PDF à la charte, images comprises, pour une relecture hors ligne. À utiliser quand on demande un PDF d'un cours ou d'un module (GOUV-01, GOUV-05…), une version à lire hors ligne ou à imprimer, ou de régénérer les PDF après une modification.
---

# Exporter les cours en PDF

Arguments possibles : références de modules (`GOUV-01 GOUV-05`), `apprenant` et `clair`. Sans référence, exporter tous les modules de la formation.

1. Depuis `outils/pdf`, installer les polices si `node_modules` manque : `npm install`. Le fond sombre demande aussi `pip install pypdf`.
2. Lancer l'export :
   - copie de relecture (par défaut, avec les encadrés « À faire ») : `node cours.js GOUV-01 GOUV-05`
   - le fond est sombre par défaut, comme les visuels ; pour une version à imprimer sur fond blanc, ajouter `--clair` (fichier suffixé `-clair`)
   - version telle que la voit l'apprenant : ajouter `--apprenant`
3. Le script contrôle les images manquantes, les blocs coupés entre deux pages ou plus hauts qu'une page, et les numéros du sommaire. S'il échoue, corriger la cause (réduire l'image, scinder l'encadré) plutôt que le contrôle.
4. Regarder le résultat avant de l'envoyer : `pdftoppm -r 45 -png` puis une planche des pages. Vérifier qu'aucun titre n'est seul en bas de page et qu'aucune image n'est coupée.
5. Envoyer les PDF de `outils/pdf/sortie/cours/` avec l'outil d'envoi de fichiers. Ils ne sont pas versionnés : ils se régénèrent depuis les sources.

Les textes viennent de `normaprep-quiz/formations/modules/`. Une correction se fait là, jamais dans le PDF. Mise en page : `outils/pdf/cours.css`. Une animation GIF est remplacée par sa vue complète, suivie de ses étapes.
