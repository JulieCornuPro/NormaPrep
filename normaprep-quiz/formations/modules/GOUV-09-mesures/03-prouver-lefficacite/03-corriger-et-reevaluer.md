---
ref: GOUV-09-03-03
titre: Corriger, puis réévaluer
validation: lu
clauses: ["ISO 27001 §10.2"]
---

Un rapport d'évaluation compte douze constats. Un an plus tard, le nouveau rapport en compte treize. Onze sont les mêmes.

L'évaluation n'améliore rien toute seule. Il faut que quelqu'un corrige, et que quelqu'un d'autre vérifie.

## Du constat à l'action

| Élément | Exemple |
|---|---|
| Constat | Deux comptes de prestataires sans second facteur |
| Cause | La procédure d'ouverture ne parle que des salariés |
| Action immédiate | Suspendre les deux comptes, puis les rouvrir avec un second facteur |
| Action sur la cause | Ajouter les prestataires à la procédure |
| Responsable, échéance | DSI, 31 janvier |
| Preuve de clôture | Extrait des comptes au 1er février et procédure mise à jour |

La ligne **cause** fait la différence. Si l'on se contente de traiter les deux comptes, le troisième prestataire arrivera au printemps sans second facteur. L'ISO 27001 demande de rechercher les causes d'une non-conformité, puis de vérifier que l'action a été efficace (clause 10.2).

![Animation : une première évaluation trouve 40 comptes protégés sur 42, on corrige les comptes et la procédure, puis la nouvelle évaluation compte 45 comptes sur 45, nouveaux prestataires compris](../images/evaluer-corriger-reevaluer.gif "Évaluer, corriger, réévaluer")

## Par quoi commencer ?

Classez les constats selon le risque qu'ils laissent ouvert. L'ordre d'apparition dans le rapport n'a aucune valeur. Une correction rapide sur un risque élevé passe devant tout le reste. Pour une correction longue, prévoyez une protection provisoire.

Certains constats seront acceptés tels quels, parce que le risque est faible et la correction coûteuse. C'est une décision du propriétaire du risque, écrite et datée.

## Les mesures s'usent

Une mesure efficace en janvier peut ne plus l'être en septembre, sans que personne ait fait d'erreur : un logiciel a été remplacé, une équipe a déménagé, les attaquants ont changé de technique.

Entre deux évaluations, un **indicateur de contrôle** (*key control indicator*, KCI) donne l'alerte.

| Mesure | Indicateur | Seuil d'alerte |
|---|---|---|
| Second facteur | Part des comptes couverts | Moins de 100 % |
| Correctifs | Correctifs critiques posés dans le délai | Moins de 95 % |
| Sauvegardes | Jours depuis le dernier test réussi | Plus de 90 jours |
| Accès des partants | Comptes encore actifs le lendemain du départ | Au moins un |

Un indicateur toujours au vert mérite aussi un contrôle. L'outil qui le calcule ignore peut-être une partie du parc. Le module « Mesurer et rendre compte » ira plus loin.

## Quand réévaluer

- À la date prévue, selon l'importance du risque : tous les six mois, un an ou deux ans.
- Après un incident que la mesure aurait dû empêcher.
- Après un changement de système, d'équipe ou de prestataire.
- Quand l'indicateur franchit son seuil.

:::retenir
Chaque constat reçoit une cause, une action, un responsable, une date et une preuve de clôture. Suivez quelques indicateurs entre deux évaluations et réévaluez après un incident ou un changement.
:::
