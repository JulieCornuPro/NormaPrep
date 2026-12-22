---
ref: GOUV-13-02-01
titre: La fiche d'un indicateur
validation: lu
clauses: ["ISO 27001 §9.1"]
---

Mars : 92 % des postes à jour. Avril : 71 %. La direction s'alarme et convoque la DSI. Explication : la personne qui calculait le chiffre est en congé, sa remplaçante a compté les ordinateurs portables rangés dans les armoires. Aucun poste n'avait changé.

## Écrire la recette

La norme ISO 27001 demande de déterminer ce que l'on mesure, par quelle méthode, quand, par qui, et qui analyse les résultats (clause 9.1). Une fiche d'une demi-page y répond.

| Rubrique | Exemple |
|---|---|
| Question | Nos postes sont-ils protégés contre les failles connues ? |
| Calcul | Postes ayant reçu les correctifs de moins de 30 jours, divisés par les postes en service |
| Ce qui est compté | Postes connectés au moins une fois dans les 30 derniers jours, prestataires compris |
| Ce qui ne l'est pas | Postes en réserve ; ils sont vérifiés avant d'être remis |
| Source | Outil de gestion du parc, comparé à l'inventaire chaque trimestre |
| Fréquence | Le premier lundi du mois |
| Qui calcule, qui répond du résultat | Technicien ; DSI |
| Cible et alerte | Cible 95 %, alerte sous 90 % |
| En cas d'alerte | La DSI présente la cause et une date au point du mardi suivant |
| Limites | Ne dit rien des téléphones ni des serveurs |

Deux personnes qui suivent cette fiche séparément doivent trouver le même chiffre. Faites l'essai une fois.

[Télécharger la fiche d'un indicateur](../documents/fiche-indicateur.docx)

## Le test SMART

Un bon indicateur est **spécifique**, **mesurable**, **atteignable**, **pertinent** et **situé dans le temps**. L'acronyme aide à repérer ce qui manque.

« Améliorer la sécurité des postes » échoue presque partout. « Porter de 80 à 95 % la part des postes à jour avant le 30 juin » passe.

## Prévoir la collecte

Un indicateur qui demande une journée de copier-coller sera abandonné au troisième mois. Regardez d'abord ce que les outils produisent déjà. Pour les autres, un relevé manuel de dix minutes reste acceptable, si une personne en est chargée et si elle a un remplaçant.

Conservez les chiffres bruts et la date d'extraction. Ils servent de preuve à l'auditeur, et de point de comparaison quand un résultat surprend.

## Changer de méthode sans tromper

Une méthode peut évoluer. Notez la date, recalculez si possible les mois précédents, et signalez la rupture sur la courbe. Sans cette note, un lecteur attribuera le changement aux équipes.

:::retenir
Chaque indicateur a une fiche : question, calcul, périmètre, source, fréquence, responsable, seuils, réaction et limites. Deux personnes doivent obtenir le même résultat. Tout changement de méthode se voit sur la courbe.
:::
