---
ref: GOUV-13-02-02
titre: Fixer une cible et un seuil d'alerte
validation: lu
clauses: ["ISO 27001 §6.2", "ISO 27001 §9.1"]
---

« Objectif : zéro incident. » Au premier trimestre, il y en a deux. Au deuxième, les équipes hésitent avant de déclarer le troisième. À la fin de l'année, l'objectif est officiellement atteint, et le RSSI apprend les incidents à la machine à café.

## D'où vient la cible ?

| Source | Exemple |
|---|---|
| Un besoin de l'activité | Redémarrer en 24 heures, parce que les clients l'exigent |
| Une obligation | Donner l'alerte dans les 24 heures |
| Le niveau de risque accepté | Aucun compte d'administration sans second facteur |
| Votre propre passé | 80 % aujourd'hui, donc 90 % dans six mois |

Les moyennes d'autres entreprises viennent en dernier. Leur taille, leur métier et leur façon de compter diffèrent, et les chiffres publiés par un vendeur servent souvent à vendre.

Mesurez deux ou trois mois avant de fixer une cible. Sans point de départ, 95 % peut être un acquis ou un rêve.

## Cible et seuil d'alerte

La **cible** est l'endroit où l'on veut arriver. Le **seuil d'alerte** est celui où l'on réagit. Entre les deux se trouve une zone à surveiller.

![Animation : la part des appareils sans mise à jour monte de 4 à 12 % en cinq mois, franchit le seuil d'alerte de 10 %, une action est engagée, puis la part redescend à 4 %](../images/alerte-au-bon-moment.gif "Part des appareils sans mise à jour récente, dans la PME")

En mai, la PME franchit son seuil de 10 %. La fiche prévoit la suite, donc personne ne débat de la gravité : la DSI cherche la cause. Un serveur de mises à jour était saturé. Il est réparé, et la part redescend en deux mois.

En regardant mieux la courbe, on voit que la hausse durait depuis janvier. La PME ajoute une règle : trois hausses de suite demandent une explication, même sous le seuil.

## Quand 100 % est-il raisonnable ?

Un petit ensemble maîtrisé peut viser 100 % : douze comptes d'administration, cinq applications essentielles. Un parc de 300 appareils n'y sera jamais, à cause des pannes, des congés et des livraisons. Exiger 100 % pousse à arranger le calcul.

Pour les incidents, évitez une cible sur leur nombre. Fixez-la sur ce que vous maîtrisez : le délai de détection, le délai de reprise, la part des actions correctives terminées.

## Qui valide ?

La personne qui répond du résultat participe au choix de la cible. Une cible imposée sans moyens produit des justifications. La direction, elle, approuve les seuils liés aux risques, puisqu'ils traduisent ce qu'elle accepte.

:::retenir
Tirez la cible de vos besoins, de vos obligations et de votre point de départ. Le seuil d'alerte déclenche une réaction déjà écrite. Surveillez aussi les hausses répétées, et ne fixez pas de cible au nombre d'incidents déclarés.
:::
