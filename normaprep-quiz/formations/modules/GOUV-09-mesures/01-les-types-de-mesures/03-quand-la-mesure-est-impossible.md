---
ref: GOUV-09-01-03
titre: Quand la mesure prévue est impossible
validation: lu
---

Dans une imprimerie, une machine à 400 000 € est pilotée par un ordinateur sous un système que l'éditeur ne maintient plus. La politique impose d'installer les correctifs sous trente jours. Il n'y a plus de correctifs. Changer l'ordinateur ferait perdre la garantie de la machine.

Trois réactions sont possibles. Ignorer la règle, arrêter la machine, ou chercher un autre moyen d'atteindre le même but.

## La mesure compensatoire

Une **mesure compensatoire** (*compensating control*) remplace celle que l'on ne peut pas appliquer et vise une protection comparable.

La question à poser est : à quoi servait la mesure d'origine ? Les correctifs évitent qu'un attaquant exploite une faille connue. S'il ne peut plus atteindre l'ordinateur, le but est en grande partie rempli.

| Ce que fait l'imprimerie | Ce que cela compense |
|---|---|
| L'ordinateur est placé sur un réseau séparé, sans accès à Internet | La faille ne peut plus être atteinte de loin |
| Les fichiers arrivent par un poste intermédiaire qui les contrôle | Un fichier piégé est arrêté avant la machine |
| Les ports USB sont bloqués | Personne n'introduit un programme par clé |
| Le réseau séparé est surveillé, une alerte part au moindre échange inhabituel | Une anomalie se voit vite |

Une seule de ces lignes n'aurait pas suffi. Il faut souvent plusieurs mesures pour en remplacer une.

## Les conditions pour qu'elle soit acceptée

- La raison de l'impossibilité est écrite et vérifiable. « C'est trop compliqué » n'en est pas une.
- L'objectif de la mesure d'origine est rappelé, et la protection obtenue s'en approche.
- Le risque restant est estimé, puis accepté par la personne habilitée.
- Une date de réexamen est fixée.

Cette démarche accompagne une dérogation à la politique, présentée dans GOUV-05. La dérogation dit que la règle n'est pas appliquée ; la mesure compensatoire dit ce que l'on fait à la place. La norme PCI DSS exige, elle aussi, que ces mesures soient justifiées et documentées.

[Télécharger la fiche de mesure compensatoire](../documents/mesure-compensatoire.docx)

:::attention
Une compensation provisoire a tendance à s'installer. Dans l'imprimerie, le remplacement de la machine est prévu dans quatre ans. La fiche le mentionne, et le comité la revoit chaque année.
:::

## Ne pas confondre

Une **contre-mesure**, au sens strict, répond à une attaque en cours : couper une connexion, bloquer un compte. Beaucoup de documents emploient ce mot pour toutes les mesures. Quand il apparaît dans un contrat ou un rapport, faites préciser.

:::retenir
Si une mesure est impossible, retrouvez son objectif et cherchez un autre moyen de l'atteindre. Écrivez la raison, le risque restant et la date de réexamen, puis faites accepter l'ensemble.
:::
