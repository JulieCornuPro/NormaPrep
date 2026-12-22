---
ref: GOUV-10-02-01
titre: L'architecture, un plan d'ensemble
validation: lu
clauses: ["ISO 27001 A.8.22", "ISO 27001 A.8.27"]
---

Une clinique a ajouté un système à chaque besoin : la prise de rendez-vous en ligne, l'imagerie, les badges, la télévision des chambres. Tous sont sur le même réseau. Un matin, un technicien venu réparer un téléviseur branche son ordinateur et voit apparaître le serveur d'imagerie.

Chaque choix était raisonnable. Personne n'avait regardé l'ensemble.

## Un plan de ville

L'**architecture d'entreprise** décrit comment les activités, les informations, les applications et les équipements s'articulent. Un urbaniste fait un travail comparable : il ne dessine pas chaque maison, il décide où passent les routes et où l'on construit l'école.

L'**architecture de sécurité** en fait partie. Elle répond à trois questions :

1. Qu'est-ce qui doit être protégé, et à quel point ? La réponse vient des besoins exprimés par les métiers.
2. Qu'est-ce qui peut rester ensemble, et qu'est-ce qui doit être séparé ?
3. À chaque passage d'une zone à l'autre, que vérifie-t-on ?

## Des zones et des passages

![Quatre zones dans la PME de logistique : internet, bureautique, expéditions, sauvegardes. Entre chaque zone, un passage avec sa vérification. Aucun chemin direct ne relie internet aux sauvegardes](../images/zones-et-passages.png "Séparer, puis contrôler les passages")

La PME regroupe les systèmes qui ont des besoins semblables. Elle contrôle ensuite les échanges entre les groupes. Un poste de bureau infecté n'atteint pas les sauvegardes, parce qu'aucun chemin direct n'y mène.

Le même raisonnement vaut pour un service en ligne. Vos données se trouvent alors chez un fournisseur : qui peut y accéder, par où entrent-elles, comment en ressortent-elles ?

## Quelques principes, écrits une fois

Un **principe d'architecture** est une règle générale qui évite de tout rediscuter à chaque projet.

| Principe | Ce qu'il change concrètement |
|---|---|
| Séparer ce qui est critique | Les expéditions ne partagent pas le réseau des visiteurs |
| Donner le minimum d'accès | Le prestataire voit une machine, pas le site entier |
| Échouer du bon côté | Si le contrôle d'accès tombe en panne, le serveur se ferme ; la porte de secours, elle, s'ouvre |
| Réutiliser ce qui est approuvé | Un seul système de connexion pour toutes les applications |
| Prévoir la sortie | On sait récupérer ses données avant de signer |

La troisième ligne mérite une remarque : le « bon côté » dépend de ce que l'on protège. Quand des vies sont en jeu, une porte doit s'ouvrir.

Cinq à dix principes suffisent. La direction les approuve, car ils orientent des dépenses.

## Avancer par étapes sûres

La clinique ne refera pas son réseau en un week-end. Elle décrit la situation visée, puis des étapes intermédiaires. D'abord l'imagerie, isolée en mars. Ensuite les visiteurs et les téléviseurs, en juin. Chaque étape doit être sûre en elle-même, car certaines durent plus longtemps que prévu.

Les solutions provisoires qui s'accumulent forment une **dette** (*technical debt*). Comme une dette financière, elle se note, avec un montant et une échéance.

:::attention
Deux cadres reviennent souvent dans ce domaine : **TOGAF**, une méthode pour construire une architecture, et **Zachman**, une grille pour la décrire. Ils servent surtout aux grandes organisations. Une PME peut commencer par un schéma d'une page, daté et juste.
:::

:::retenir
L'architecture donne une vue d'ensemble : ce qui va ensemble, ce que l'on sépare, ce que l'on vérifie aux passages. Écrivez quelques principes, visez une situation cible et avancez par étapes qui restent sûres.
:::
