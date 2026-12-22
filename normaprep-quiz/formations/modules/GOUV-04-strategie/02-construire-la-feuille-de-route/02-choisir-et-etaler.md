---
ref: GOUV-04-02-02
titre: Choisir les chantiers et les étaler
validation: lu
clauses: ["NIS2 art. 21"]
---

La liste des chantiers est toujours trop longue. Le RSSI de la PME en compte sept. Avec trois personnes à l'informatique et un RSSI deux jours par semaine, les lancer ensemble garantirait sept retards.

## Comparer l'effet et l'effort

On note pour chaque chantier l'**effet** attendu sur les objectifs et les risques, puis l'**effort** en jours de travail. Le prix d'achat compte aussi, mais dans une petite équipe, ce sont souvent les jours qui manquent.

| Chantier | Axe | Effet | Effort |
|---|---|---|---|
| A. Second facteur sur tous les accès à distance | 1 | Fort | 10 jours |
| B. Sauvegardes isolées et testées | 1 | Fort | 25 jours |
| C. Plan de continuité des expéditions | 1 | Fort | 30 jours |
| D. Clauses de sécurité chez les fournisseurs essentiels | 2 | Moyen | 15 jours |
| E. Réseau du futur entrepôt | 3 | Fort | 35 jours |
| F. Certification ISO 27001 | 2 | Fort | 105 jours |
| G. Surveillance des alertes par un prestataire | 1 | Moyen | 20 jours |

![Les sept chantiers placés selon leur effet et leur effort. Second facteur et sauvegardes : effet fort, effort faible, à lancer d'abord. La certification : effet fort, effort élevé, à découper](../images/effet-et-effort.png "Par où commencer ?")

Un effet fort pour un faible effort passe en premier. Un chantier lourd mais utile, comme la certification, se découpe en étapes. Les chantiers d'effet faible attendent, ou disparaissent.

## Tenir compte de l'ordre

Certains chantiers en conditionnent d'autres. L'entrepôt ouvre au début de l'année 3 : son réseau se prépare en année 2, quelle que soit sa note. La certification demande des preuves accumulées pendant plusieurs mois ; elle vient donc après les premières mesures.

Une date imposée par la loi ou par un contrat passe avant le classement.

## Compter ses forces

L'équipe peut consacrer cent jours par an à ces chantiers. Le RSSI en planifie quatre-vingts et en garde vingt pour les imprévus : un incident, une absence, une demande urgente d'un client.

| Année | Chantiers | Jours prévus |
|---|---|---|
| 1 | A, B, C, D | 80 |
| 2 | E, G, première étape de F | 35 + 20 + 25 = 80 |
| 3 | Suite de F | 80 |

![Animation : la feuille de route se remplit année après année, avec 80 jours planifiés sur 100 et une réserve de 20 jours](../images/feuille-de-route.gif "Une feuille de route à la mesure de l'équipe")

[Télécharger la feuille de route à compléter](../documents/feuille-de-route.xlsx)

Le fichier additionne les jours par année et signale les années surchargées.

## Écrire ce que l'on ne fera pas

La PME a aussi noté deux renoncements : pas de salle informatique de secours, trop chère pour le besoin, et pas de surveillance vingt-quatre heures sur vingt-quatre avant l'année 2. Chacun laisse un risque, que la direction accepte en connaissance de cause. Ces lignes évitent de reprendre le même débat tous les six mois.

NIS2 raisonne de façon comparable : les mesures doivent être appropriées et **proportionnées**, en tenant compte notamment de l'état de l'art, du coût, de la taille de l'entité et de son exposition aux risques (article 21).

:::retenir
Classez les chantiers selon leur effet et leur effort, puis corrigez l'ordre avec les dépendances et les dates imposées. Planifiez moins que votre capacité, et écrivez ce à quoi vous renoncez.
:::
