---
ref: GOUV-08-01-03
titre: Les critères de risque
validation: lu
clauses: ["ISO 27005", "ISO 27001 §6.1.2"]
---

Deux analystes qui évaluent le même risque sans critères communs arrivent à deux conclusions différentes, et la direction ne peut pas comparer des risques venus de services qui ne parlent pas la même langue. Les critères de risque règlent ce problème. Ils se fixent **avant** l'analyse, au moment d'établir le contexte, et la direction les approuve.

## Les échelles

Une échelle de **gravité** décrit les conséquences d'un événement pour l'organisation. Une échelle de **vraisemblance** décrit la probabilité qu'il se produise. Quatre niveaux suffisent le plus souvent ; un nombre pair évite le réflexe de tout classer au milieu.

| Niveau | Gravité | Exemple de critère |
|---|---|---|
| G1 | Mineure | Gêne interne, sans conséquence pour les clients |
| G2 | Significative | Dégradation visible d'un service, perte financière limitée |
| G3 | Grave | Interruption d'une activité importante, atteinte à l'image, manquement réglementaire |
| G4 | Critique | Atteinte durable à la survie de l'activité, à la sécurité des personnes ou à des obligations essentielles |

| Niveau | Vraisemblance | Exemple de critère |
|---|---|---|
| V1 | Peu vraisemblable | Nécessite des moyens importants et une forte motivation de l'attaquant |
| V2 | Vraisemblable | Réalisable par un attaquant compétent qui cible l'organisation |
| V3 | Très vraisemblable | Réalisable avec des moyens courants ; déjà observé dans le secteur |
| V4 | Quasi certain | Se produira sans mesure supplémentaire ; s'est déjà produit |

Ces exemples sont des points de départ : chaque organisation précise les critères avec ses propres seuils, par exemple un montant de perte, une durée d'interruption, un nombre de clients concernés.

## La grille de décision

Le croisement des deux échelles donne une **cartographie** et, surtout, une règle de décision : ce que l'on fait d'un risque selon sa case.

| | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 | Élevé | Élevé | Élevé | Élevé |
| G3 | Moyen | Moyen | Élevé | Élevé |
| G2 | Faible | Moyen | Moyen | Élevé |
| G1 | Faible | Faible | Faible | Moyen |

| Niveau | Règle de décision proposée |
|---|---|
| Élevé | Traitement obligatoire ; tout risque résiduel élevé est accepté par la direction générale |
| Moyen | Traitement à planifier ; acceptation possible par le propriétaire du risque, avec justification |
| Faible | Acceptable en l'état ; surveillance courante |

Le placement des niveaux dans la grille traduit l'appétit pour le risque. Une organisation prudente classera plus de cases en « élevé » ; c'est un choix de la direction, pas un réglage technique.

[Télécharger le modèle de critères de risque](../documents/criteres-de-risque.docx)

:::attention
Changer d'échelle en cours de route rend les analyses incomparables d'une année sur l'autre. Si les critères doivent évoluer, réévaluez les risques existants avec les nouveaux critères et gardez une trace de la décision.
:::

## Une taxonomie commune

Au-delà des échelles, il faut s'entendre sur les mots : ce qu'est un « actif critique », une « donnée sensible », un « incident majeur ». Un glossaire court, partagé par tous les services, évite que chacun interprète à sa manière et permet de consolider les analyses.

:::retenir
Les critères de risque (échelles de gravité et de vraisemblance, grille de décision) sont fixés avant l'analyse et approuvés par la direction. Ils traduisent l'appétit pour le risque et rendent les analyses comparables.
:::
