---
ref: GOUV-09-02-01
titre: Du risque à la mesure
validation: lu
clauses: ["ISO 27001 §6.1.3"]
---

La comptable reçoit un courriel d'un fournisseur connu : « Nous avons changé de banque, voici nos nouvelles coordonnées. » Elle met à jour la fiche et règle la facture suivante, 60 000 €. Le fournisseur appelle trois semaines plus tard pour réclamer son argent. Le courriel venait d'un escroc.

L'entreprise voisine a vécu la même chose. Elle a acheté un logiciel. Prenons un autre chemin, en quatre étapes.

![Chaîne en quatre étapes : le risque de faux changement de coordonnées bancaires, l'objectif, la mesure de rappel téléphonique, la preuve dans le journal des rappels](../images/du-risque-a-la-preuve.png "Risque, objectif, mesure, preuve")

## 1. Décrire le risque

« Un escroc se fait passer pour un fournisseur et obtient qu'un paiement soit envoyé sur son compte. » La phrase nomme un auteur, un moyen et une conséquence. « Risque de fraude » serait trop vague pour choisir quoi que ce soit.

## 2. Écrire l'objectif

L'**objectif de la mesure** (*control objective*) décrit le résultat attendu, sans citer d'outil.

> Aucun changement de coordonnées bancaires n'est appliqué sans confirmation du fournisseur par un moyen que l'escroc ne contrôle pas.

Cette étape évite de tomber amoureux d'une solution. Elle fournit aussi le critère qui servira à l'évaluer.

## 3. Comparer plusieurs moyens

| Option | Atteint l'objectif ? | Coût | Effet sur le travail |
|---|---|---|---|
| Rappeler le fournisseur au numéro déjà connu | Oui, si le numéro vient de notre fichier et non du courriel | Presque nul | Cinq minutes, six fois par mois |
| Logiciel qui vérifie les comptes bancaires | En grande partie | 6 000 € par an | Automatique |
| Session de sensibilisation | En partie : elle dépend de la vigilance du moment | 1 500 € | Une heure par an |
| Double validation des paiements | Non : les deux personnes verraient les mêmes fausses coordonnées | Nul | Dix minutes par jour |

La dernière ligne surprend. La double validation est une bonne mesure, contre un autre risque : le salarié qui voudrait se payer lui-même.

L'entreprise retient le rappel, complété par la sensibilisation. Le logiciel deviendra intéressant si le nombre de changements augmente.

## 4. Prévoir la preuve

Avant de lancer la mesure, on décide comment on saura qu'elle fonctionne. Ici, la comptable note dans un journal la date, le numéro appelé et la personne jointe. Une fois par trimestre, le directeur financier compare ce journal avec la liste des coordonnées modifiées. Sept changements et cinq rappels, cela fait deux questions à poser.

## Les mauvais départs

- « Il reste 8 000 € à dépenser avant décembre. »
- « Le concurrent l'a installé. »
- « Le fournisseur nous fait une remise jusqu'à vendredi. »

Ces phrases annoncent un achat sans risque identifié. Demandez alors lequel il réduit, et de combien.

:::retenir
Décrivez le risque, puis l'objectif sans nommer d'outil. Comparez plusieurs moyens de l'atteindre et prévoyez la preuve avant de commencer. Une bonne mesure contre un risque peut être inutile contre un autre.
:::
