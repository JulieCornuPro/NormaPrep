---
ref: GOUV-04-03-01
titre: Composer avec les contraintes
validation: lu
---

Le plan prévoyait d'héberger les sauvegardes chez un fournisseur bon marché. Le service juridique découvre que le contrat d'un client interdit de sortir ses données de l'Union européenne, et ce fournisseur les stocke ailleurs. Trois semaines de travail sont perdues. La question aurait pris dix minutes au départ.

Une **contrainte** est une limite que l'on ne choisit pas. Connue tôt, elle oriente la solution ; découverte tard, elle la fait échouer.

## Les contraintes à vérifier

| Contrainte | La question à poser au départ | Une réponse possible |
|---|---|---|
| Juridique et contractuelle | Une loi ou un contrat limite-t-il nos choix ? | Un hébergement dans l'Union européenne |
| Budget | Combien pouvons-nous dépenser, maintenant et chaque année ensuite ? | Une solution plus simple, ou étalée |
| Compétences | Qui saura faire fonctionner cette solution ? | Former une personne, ou confier l'exploitation à un prestataire |
| Temps | Quelles périodes sont interdites ? | Aucun changement en novembre et décembre, pendant le pic des livraisons |
| Technique | Avec quoi faut-il rester compatible ? | Isoler l'ancienne application au lieu de la remplacer |
| Physique | Les locaux s'y prêtent-ils ? | Une copie à distance si le bâtiment est inondable |
| Humaine et culturelle | Comment les équipes vont-elles réagir ? | Un essai avec dix volontaires avant de généraliser |
| Organisation | Qui peut dire non, et l'avons-nous consulté ? | Un membre de la direction qui soutient le projet |

Le coût annuel est celui que l'on oublie le plus. Un outil à 15 000 € avec 6 000 € de maintenance et dix jours d'administration par an aura coûté 33 000 € au bout de trois ans, sans compter les trente jours de travail.

## Contrainte ou habitude ?

Certaines limites se discutent. « On ne peut pas couper le serveur la nuit » était vrai quand les camions partaient à quatre heures ; ils partent maintenant à sept heures. Demandez d'où vient la règle, et qui peut la changer. Une loi ne se négocie pas, un calendrier parfois.

## La résistance des équipes

Les conducteurs refusent le second facteur sur leur téléphone personnel. Leur argument est solide : l'entreprise n'a pas à installer quoi que ce soit sur leur appareil. Le RSSI propose une petite clé physique, accrochée au trousseau du camion. Le refus disparaît.

Quand une équipe résiste, cherchez ce que la mesure lui coûte. Dans chaque service, une personne volontaire peut relayer les questions et les difficultés ; on l'appelle souvent un **référent sécurité** (*security champion*).

:::a-faire Exemple vécu
Ajouter une contrainte découverte trop tard dans un projet réel (anonymisé), et la question qui aurait permis de la voir venir.
:::

:::retenir
Passez les contraintes en revue avant de choisir une solution : droit et contrats, budget sur plusieurs années, compétences, calendrier, technique, locaux, équipes, décideurs. Vérifiez ensuite lesquelles peuvent bouger.
:::
