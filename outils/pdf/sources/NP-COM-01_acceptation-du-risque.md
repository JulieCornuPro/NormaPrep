---
ref: NP-COM-01
type: Formulaire · Gestion des risques
titre: Formulaire d'acceptation du risque
version: 1.0
module: GOUV-08
references: ISO 27001 §6.1.3 · ISO 27005
---

> Modèle NormaPrep. Une acceptation de risque est une décision : elle est prise au niveau prévu par les critères de risque, limitée dans le temps, puis revue. Le demandeur ne signe pas sa propre acceptation.

# 1. Identification

| Champ | Valeur |
|---|---|
| Référence au registre des risques | [R-000] |
| Intitulé du risque | [Description courte du scénario] |
| Activité ou système concerné | [Processus, application, site] |
| Propriétaire du risque | [Fonction] |
| Demande présentée par | [Fonction] |
| Date de la demande | [jj/mm/aaaa] |

# 2. Évaluation

| Champ | Valeur |
|---|---|
| Niveau de risque initial | [Gravité G_, vraisemblance V_ : niveau] |
| Mesures déjà en place | [Liste des mesures qui réduisent le risque] |
| Niveau de risque résiduel | [Gravité G_, vraisemblance V_ : niveau] |
| Mesures complémentaires écartées | [Mesures envisagées et non retenues, avec leur coût] |

# 3. Justification

> Expliquez pourquoi le risque résiduel est acceptable : coût des mesures supplémentaires au regard de la perte évitée, contrainte technique, durée limitée, mesures compensatoires.

[Justification]

# 4. Conditions

| Champ | Valeur |
|---|---|
| Durée de l'acceptation | [jusqu'au jj/mm/aaaa, au plus 12 mois] |
| Conditions de maintien | [Par exemple : surveillance renforcée, aucun incident lié, mise en œuvre d'une mesure avant telle date] |
| Indicateur de suivi | [KRI et seuil qui déclenchent une réévaluation] |
| Événements qui annulent l'acceptation | [Incident, changement de périmètre, nouvelle obligation] |

# 5. Avis et décision

| Rôle | Avis ou décision | Nom et fonction | Date et signature |
|---|---|---|---|
| Responsable de la sécurité | [Favorable / réservé / défavorable, motif] | [ ] | [ ] |
| Propriétaire du risque | [Accepté / refusé] | [ ] | [ ] |
| Direction générale (si risque élevé) | [Accepté / refusé] | [ ] | [ ] |

:::attention
Le responsable de la sécurité donne un avis ; il ne signe pas l'acceptation d'un risque métier à la place du propriétaire.
:::
