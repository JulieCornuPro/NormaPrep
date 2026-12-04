---
ref: GOUV-08-03-01
titre: Traiter les risques
validation: lu
clauses: ["ISO 27001 §6.1.3", "ISO 27005"]
---

Pour chaque risque qui dépasse le niveau acceptable, il faut choisir une réponse. Les options sont peu nombreuses ; ce qui distingue une bonne gouvernance, c'est la façon dont le choix est fait, approuvé et tracé.

## Les options

| Option | Principe | Exemple | Point de vigilance |
|---|---|---|---|
| Réduire | Diminuer la vraisemblance ou la gravité par des mesures | Authentification multifacteur, segmentation du réseau, sauvegardes isolées | Il reste toujours un risque résiduel, et les mesures ont un coût récurrent |
| Éviter | Renoncer à l'activité ou modifier le projet pour supprimer la source du risque | Ne pas ouvrir un service en ligne tant qu'il n'est pas sécurisé | Opportunité perdue ; décision qui revient au métier, pas à la sécurité |
| Transférer ou partager | Faire porter tout ou partie des conséquences financières par un tiers | Cyberassurance, clauses contractuelles avec un prestataire | La responsabilité vis-à-vis des clients et des régulateurs reste à l'organisation |
| Accepter | Ne rien faire de plus, de façon consciente et formelle | Une panne mineure dont le traitement coûterait plus que ses conséquences | Accepter n'est pas oublier : le risque reste au registre et il est suivi |

Ces options se combinent souvent : on réduit un risque par des mesures, on transfère une partie du résidu par une assurance, et on accepte formellement ce qui reste.

## Le transfert ne transfère pas la responsabilité

Une cyberassurance rembourse une partie des pertes financières. Elle ne rend pas les données volées, ne répare pas la confiance des clients et n'exonère pas l'organisation de ses obligations, par exemple de notification d'incident. De même, confier un service à un prestataire ne transfère pas la responsabilité de sa sécurité : l'organisation reste comptable du choix de ce prestataire et de son contrôle. Les assureurs demandent d'ailleurs de plus en plus la preuve de mesures de base avant de couvrir.

## Choisir les mesures

Chaque mesure retenue répond à un risque identifié. Une mesure achetée parce qu'elle est à la mode ou parce qu'il reste du budget en fin d'année crée des coûts, de la complexité et un faux sentiment de sécurité.

Le coût d'une mesure reste proportionné à ce qu'elle protège, en comptant la valeur métier, les conséquences juridiques et l'atteinte à l'image, pas seulement le prix du matériel.

Pour une organisation certifiée ISO 27001, les mesures retenues sont rapprochées de l'annexe A dans la **déclaration d'applicabilité**, et le **plan de traitement** fixe pour chacune un responsable, une échéance et des moyens.

## Accepter un risque, formellement

L'acceptation d'un risque résiduel est une décision, pas une absence de décision. Elle passe par un **formulaire d'acceptation** qui indique le risque, son niveau résiduel, les mesures déjà en place, la raison de l'acceptation, sa durée et le décideur.

Le niveau de décision suit la grille approuvée par la direction : le propriétaire du risque accepte dans sa délégation, la direction générale au-delà. Le responsable de la sécurité donne son avis ; il ne signe pas l'acceptation d'un risque métier à la place du propriétaire.

[Télécharger le modèle de formulaire d'acceptation du risque](../documents/formulaire-acceptation-risque.docx)

:::a-faire Schéma
Arbre de décision du traitement : le risque est-il au-dessus du seuil ? Si non, accepter et surveiller. Si oui, peut-on l'éviter sans renoncer à un objectif essentiel ? Sinon, réduire par des mesures, puis transférer éventuellement une partie, puis accepter formellement le résidu au bon niveau.
:::

:::retenir
Quatre options : réduire, éviter, transférer ou partager, accepter. Le transfert ne transfère jamais la responsabilité. Toute acceptation est formelle, décidée par le propriétaire du risque ou la direction selon le niveau, et le risque accepté reste suivi.
:::
