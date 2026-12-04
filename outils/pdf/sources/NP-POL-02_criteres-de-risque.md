---
ref: NP-POL-02
type: Modèle de critères · Gestion des risques
titre: Critères d'appréciation et d'acceptation des risques
version: 1.0
module: GOUV-08
references: ISO 27001 §6.1.2 · ISO 27005 · EBIOS RM
---

> Modèle NormaPrep. Ces critères se fixent avant toute analyse de risques et sont approuvés par la direction. Remplacez les champs entre crochets et adaptez les seuils à votre activité. Supprimez ensuite les consignes.

| Champ | Valeur |
|---|---|
| Organisation | [Organisation] |
| Version | [1.0] |
| Approuvés par | [fonction, instance et date de la décision] |
| Prochaine revue | [jj/mm/aaaa] |

# 1. Appétit pour le risque

> Quelques phrases suffisent. Elles disent ce que l'organisation accepte de risquer pour atteindre ses objectifs, et ce qu'elle refuse.

[Organisation] accepte des risques [modérés] pour développer ses activités. Elle ne tolère pas de risque élevé portant sur [la sécurité des personnes / la conformité réglementaire / la continuité de ses services essentiels].

# 2. Échelle de gravité

> Remplacez les exemples par vos propres seuils : montant de perte, durée d'interruption, nombre de clients concernés, obligations en jeu.

| Niveau | Libellé | Critères |
|---|---|---|
| G1 | Mineure | [Gêne interne, sans conséquence pour les clients ; perte inférieure à X €] |
| G2 | Significative | [Dégradation visible d'un service pendant moins de X heures ; perte entre X et Y €] |
| G3 | Grave | [Interruption d'une activité importante ; manquement réglementaire ; atteinte à l'image dans la presse] |
| G4 | Critique | [Atteinte à la survie de l'activité, à la sécurité des personnes, ou à une obligation essentielle] |

# 3. Échelle de vraisemblance

| Niveau | Libellé | Critères |
|---|---|---|
| V1 | Peu vraisemblable | [Nécessite des moyens importants et une forte motivation ; jamais observé dans le secteur] |
| V2 | Vraisemblable | [Réalisable par un attaquant compétent qui cible l'organisation] |
| V3 | Très vraisemblable | [Réalisable avec des moyens courants ; déjà observé dans le secteur] |
| V4 | Quasi certain | [Se produira sans mesure supplémentaire ; déjà survenu dans l'organisation] |

# 4. Grille de niveau de risque

> Le placement des niveaux traduit l'appétit pour le risque. Une organisation prudente classe davantage de cases en « élevé ».

| Gravité \ Vraisemblance | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 | [Élevé] | [Élevé] | [Élevé] | [Élevé] |
| G3 | [Moyen] | [Moyen] | [Élevé] | [Élevé] |
| G2 | [Faible] | [Moyen] | [Moyen] | [Élevé] |
| G1 | [Faible] | [Faible] | [Faible] | [Moyen] |

# 5. Règles de décision

| Niveau | Traitement | Qui peut accepter le risque résiduel |
|---|---|---|
| Élevé | [Obligatoire, plan de traitement sous X mois] | [Direction générale] |
| Moyen | [À planifier] | [Propriétaire du risque, avec justification] |
| Faible | [Acceptable en l'état, surveillance courante] | [Propriétaire du risque] |

:::attention
Toute acceptation de risque est consignée sur un formulaire d'acceptation et inscrite au registre des risques, avec une date de revue.
:::

# 6. Revue des critères

> Indiquez quand les critères sont revus (par exemple chaque année, ou après un changement important). Si les critères changent, réévaluez les risques existants avec les nouveaux critères.

Les présents critères sont revus [chaque année] par [instance] et à chaque changement important de l'activité, de l'organisation ou des obligations.
