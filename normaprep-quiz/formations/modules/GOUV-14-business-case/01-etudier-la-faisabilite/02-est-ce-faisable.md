---
ref: GOUV-14-01-02
titre: Est-ce faisable chez nous ?
validation: lu
clauses: ["ISO 27001 A.5.8", "ISO 27001 A.8.16"]
---

Une école achète une solution de surveillance reconnue. Elle fonctionne très bien, partout ailleurs. Dans l'école, la moitié des postes appartient aux enseignants, qui refusent l'installation. Le projet s'arrête après la facture.

L'**étude de faisabilité** (*feasibility analysis*) répond à une question simple : cette solution peut-elle marcher ici, avec nos moyens et nos contraintes ? Elle se fait avant de chiffrer en détail. Pour un projet moyen, quelques jours suffisent.

## Cinq angles

| Angle | Questions | Dans la PME |
|---|---|---|
| Technique | Compatible avec l'existant ? Couvre-t-il ce qui compte ? | Un serveur ancien n'accepte pas l'agent de surveillance |
| Humain | Qui s'en occupe ? Qui répond la nuit ? | Il faut une personne joignable, avec le droit d'isoler un serveur |
| Juridique | Contrats, données confiées, information des salariés ? | Les journaux contiennent des noms : avis juridique demandé |
| Calendrier | Que faut-il avant ? Quelles périodes éviter ? | Rien en novembre et décembre |
| Financier | Ordre de grandeur compatible avec le budget ? | Entre 30 000 et 60 000 € sur trois ans |

Un « non » franc sur un seul angle suffit à écarter une option. Mieux vaut l'apprendre au bout de trois jours que de trois mois.

L'angle humain est le plus oublié. Un prestataire qui appelle à 3 heures du matin n'aide personne si le téléphone est éteint, ou si celui qui décroche n'a pas le droit de décider.

[Télécharger l'étude de faisabilité](../documents/etude-de-faisabilite.docx)

## Essayer avant d'acheter

Une **preuve de concept** (*proof of concept*, PoC) est un essai limité, chez vous, avec vos données. Fixez ses règles avant de commencer :

- un périmètre : trois serveurs et dix postes ;
- une durée : trente jours ;
- des critères de réussite écrits : une attaque simulée est signalée en moins d'une heure, moins de cinq fausses alertes par semaine ;
- une date de décision, et le nom de la personne qui décide.

Sans critères écrits, l'essai réussit toujours. On s'est habitué à l'outil, le fournisseur a été aimable, et personne ne veut recommencer.

:::exemple Trente jours d'essai
La PME teste deux prestataires. Le premier signale l'attaque simulée en douze minutes, avec onze fausses alertes la première semaine et deux la dernière. Le second appelle au bout de trois heures. Le premier est retenu pour la suite. L'essai montre aussi que l'astreinte de la DSI n'existe que sur le papier : elle est organisée avant toute demande de budget.
:::

## Associer les bonnes personnes tôt

Exploitation, finance, juridique, métiers : chacun voit un obstacle différent. Une personne consultée au début devient souvent un soutien. La même personne, découvrant le projet en séance, posera la question que vous n'aviez pas prévue.

:::retenir
Examinez la faisabilité technique, humaine, juridique, calendaire et financière avant de chiffrer en détail. Un essai limité a des critères de réussite écrits à l'avance. Associez dès ce moment ceux qui feront vivre la solution.
:::
