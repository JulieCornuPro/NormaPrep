---
ref: GOUV-02-03-01
titre: La matrice RACI
validation: lu
clauses: ["ISO 27001 A.5.2"]
---

« Qui s'occupe des sauvegardes ? » Dans la PME de logistique, trois personnes lèvent la main. « Et qui répond du résultat si la restauration échoue ? » Les mains redescendent.

La matrice **RACI** pose ces deux questions séparément, pour chaque activité.

## Quatre lettres

| Lettre | En anglais | Signification | Combien ? |
|---|---|---|---|
| R | *Responsible* | Réalise le travail | Une ou plusieurs personnes |
| A | *Accountable* | Rend des comptes sur le résultat : s'assure que le travail est fait, le valide, en répond | Une seule |
| C | *Consulted* | Est consulté avant ou pendant : son avis compte, on lui répond | Peu |
| I | *Informed* | Est informé du résultat | Ceux à qui l'information sert |

Le R et le A se confondent facilement en français, où « responsable » peut désigner les deux. Pour trancher, demandez qui la direction appellera si l'activité n'a pas été faite. Cette personne est le A.

## Remplir une ligne

Prenons le test de restauration des sauvegardes.

![Matrice animée : le test de restauration est attribué ligne par ligne. Les techniciens et le prestataire réalisent, le responsable informatique rend des comptes, le directeur des opérations est consulté, le RSSI et la direction sont informés](../images/matrice-raci.gif "Attribuer le test de restauration")

Les techniciens et le prestataire réalisent le test. Le responsable informatique en répond. Le directeur des opérations est consulté, car c'est lui qui sait quelles données doivent revenir en premier. Le RSSI et le directeur général reçoivent le résultat.

## Une matrice pour quelques activités

| Activité | Direction générale | RSSI | Responsable informatique | Directeur des opérations | Prestataire |
|---|---|---|---|---|---|
| Approuver la politique de sécurité | A | R | C | C | I |
| Tester la restauration des sauvegardes | I | I | A | C | R |
| Revoir les accès au système d'expédition | I | C | R | A | |
| Notifier un incident aux autorités | A | R | C | C | C |

Quand la même fonction réalise et rend des comptes, notez A/R. Sur la troisième ligne, le A revient au métier : le directeur des opérations sait qui a encore besoin d'un accès, l'informatique se charge des modifications.

Écrivez des fonctions dans les colonnes, comme ici, et non des noms : la matrice reste juste quand quelqu'un part.

[Télécharger la matrice RACI à compléter](../documents/matrice-raci.xlsx)

Le modèle signale les lignes qui n'ont aucun A ou qui en ont plusieurs, et compte les A de chaque rôle.

## Par où commencer

Une matrice de quatre-vingts lignes ne sera lue par personne. Commencez par une dizaine d'activités : celles qui touchent plusieurs services, et celles qui ont déjà mal tourné. Remplissez-la en réunion avec les personnes concernées, car le désaccord sur une case est justement ce qu'il faut faire apparaître.

:::retenir
Le R réalise, le A rend des comptes, le C donne son avis, le I est informé. Chaque activité a un seul A. La matrice se remplit à plusieurs, avec des fonctions plutôt que des noms.
:::
