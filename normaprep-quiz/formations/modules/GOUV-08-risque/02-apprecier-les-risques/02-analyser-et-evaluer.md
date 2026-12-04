---
ref: GOUV-08-02-02
titre: Analyser et évaluer
validation: lu
---

L'analyse donne à chaque risque un niveau, à partir de sa gravité et de sa vraisemblance. L'évaluation compare ce niveau aux critères pour décider de ce qu'on en fait. Ces deux étapes transforment une liste de risques en liste de priorités.

## Qualitatif ou quantitatif

| | Analyse qualitative | Analyse quantitative |
|---|---|---|
| Principe | Des échelles décrites (G1 à G4, V1 à V4) appliquées par des personnes qui connaissent le sujet | Des valeurs chiffrées : fréquence attendue, montant des pertes |
| Atouts | Rapide, applicable même sans données | Parle le langage financier de la direction, permet de comparer le coût d'une mesure à la perte évitée |
| Limites | Dépend du jugement des évaluateurs | Données souvent absentes ou fragiles, en particulier pour les atteintes à l'image ou aux informations |

La plupart des organisations travaillent en qualitatif et passent au quantitatif pour quelques décisions d'investissement importantes. Dans les deux cas, on note les hypothèses et les limites des données : une analyse dont on ignore les fondements ne peut pas être discutée.

## Le calcul quantitatif classique

Pour un risque donné, on estime la perte à chaque occurrence, puis la perte moyenne par an :

```latex
\text{SLE} = \text{valeur de l'actif} \times \text{facteur d'exposition} \qquad \text{ALE} = \text{SLE} \times \text{ARO}
```

La SLE (*single loss expectancy*) est la perte attendue pour un incident ; le facteur d'exposition est la part de la valeur perdue. L'ARO (*annualized rate of occurrence*) est le nombre d'incidents attendus par an. L'ALE (*annualized loss expectancy*) est la perte annuelle attendue.

:::exemple Un calcul d'ordre de grandeur
Une interruption de la boutique en ligne coûte environ 40 000 € par journée. On en attend une tous les deux ans (ARO = 0,5). La perte annuelle attendue est de 20 000 €. Une solution de secours qui coûte 8 000 € par an et divise par quatre la fréquence des interruptions ramène la perte attendue à 5 000 € : elle se justifie, puisqu'elle évite 15 000 € de pertes pour 8 000 € de coût.
:::

:::a-faire Vérification
Faire relire l'exemple chiffré ci-dessus et l'adapter à un secteur de la clientèle cible (PME industrielle, établissement de santé, collectivité).
:::

## Ce qui fausse l'analyse

- **Oublier les mesures existantes** : on surestime alors le risque, et on finance des mesures en double.
- **Ignorer les enchaînements** : plusieurs faiblesses mineures combinées (un accès trop large, un poste non mis à jour, une absence de journalisation) peuvent produire un scénario grave. C'est précisément ce que les méthodes par scénarios d'attaque, comme EBIOS Risk Manager, font apparaître.
- **Laisser un seul service évaluer** : l'informatique sous-estime souvent les conséquences métier, les métiers surestiment parfois la vraisemblance.

## Évaluer : passer aux décisions

L'évaluation place chaque risque dans la grille de décision approuvée par la direction (section « Les critères de risque ») : traitement obligatoire, traitement à planifier, ou risque acceptable en l'état. Elle fixe l'ordre de traitement, en commençant par les risques élevés qui touchent les activités les plus critiques.

:::retenir
L'analyse note chaque risque en gravité et en vraisemblance, en tenant compte des mesures existantes et des enchaînements possibles. L'évaluation compare ce niveau aux critères approuvés pour en tirer des priorités. Le quantitatif sert surtout à justifier les investissements importants.
:::
