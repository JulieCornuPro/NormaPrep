---
ref: GOUV-12-01-01
titre: Savoir de qui l'on dépend
validation: lu
clauses: ["ISO 27001 A.5.19", "ISO 27001 A.5.21", "NIS2 art. 21"]
---

Un lundi, un cabinet dentaire ne peut plus afficher ses rendez-vous ni encaisser les patients. Deux logiciels différents, achetés à deux éditeurs différents. Le secrétariat appelle les deux supports et obtient la même réponse : leur hébergeur est en panne. C'est le même, dans une ville que personne au cabinet ne saurait situer.

## Trois mots à distinguer

- Un **tiers** (*third party*) est une organisation avec laquelle vous avez un contrat : éditeur, hébergeur, nettoyage, agence d'intérim.
- Une **quatrième partie** (*fourth party*) est le fournisseur de votre fournisseur. Vous ne la choisissez pas, et vous la découvrez souvent pendant une panne.
- La **chaîne d'approvisionnement** (*supply chain*) comprend l'ensemble, y compris les composants : pièces, logiciels, bibliothèques de programmation.

![Deux logiciels de l'entreprise, l'application d'expédition et la paie, dépendent de deux éditeurs différents, mais du même hébergeur et du même centre de données](../images/chaine-de-dependances.png "Deux contrats, un seul point de panne")

## Dresser la liste

La comptabilité est la meilleure source : tout fournisseur finit par envoyer une facture. Complétez avec les achats, l'informatique et une question aux services : « Quels outils en ligne utilisez-vous sans facture ? » Les outils gratuits contiennent parfois le fichier des clients.

La PME de logistique trouve 210 fournisseurs. Elle ne va pas les évaluer tous.

## Trier par conséquence

Le montant du contrat ne dit rien du risque. La société de nettoyage coûte peu, et elle possède les clés de tous les bureaux.

1. Si ce fournisseur s'arrête, combien de temps tenons-nous ?
2. Quelles informations voit-il ou conserve-t-il ?
3. Peut-il entrer dans nos systèmes ou nos locaux ?

| Niveau | Critère | Dans la PME | Effort |
|---|---|---|---|
| Essentiel | Son arrêt bloque une activité en moins d'une journée, ou il administre nos systèmes | 6 : application d'expédition, hébergeur, opérateur, maintenance informatique, sauvegardes, carburant | Évaluation complète, suivi régulier, plan de sortie |
| Important | Il détient des informations confidentielles, ou accède aux locaux | 21 : paie, intérim, nettoyage, alarme | Questionnaire court, clauses types |
| Courant | Rien de tout cela | 183 : fournitures, emballages | Conditions d'achat habituelles |

Le carburant n'a rien d'informatique. Sans lui, aucun colis ne part.

## Repérer les points communs

Pour les six fournisseurs essentiels, demandez sur qui ils s'appuient eux-mêmes. Vous verrez peut-être le même nom deux fois. On parle de **risque de concentration** : plusieurs services tombent ensemble.

Ce n'est pas forcément à corriger. Un grand hébergeur peut être plus solide que deux petits. La direction doit seulement le savoir, et l'avoir prévu dans son plan de secours.

:::retenir
Partez des factures, puis triez selon les conséquences d'un arrêt, les informations détenues et les accès. Réservez l'effort à quelques fournisseurs essentiels, et demandez-leur de qui ils dépendent.
:::
