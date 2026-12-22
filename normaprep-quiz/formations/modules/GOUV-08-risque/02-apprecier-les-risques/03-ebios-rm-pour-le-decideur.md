---
ref: GOUV-08-02-03
titre: EBIOS Risk Manager, vu par le décideur
validation: lu
clauses: ["EBIOS RM (ANSSI)"]
---

EBIOS Risk Manager est la méthode d'appréciation et de traitement des risques numériques publiée par l'ANSSI avec le soutien du Club EBIOS. Elle est très utilisée en France, notamment dans le secteur public et chez les opérateurs régulés. Cette section ne vous apprend pas à la conduire : elle vous donne ce qu'un dirigeant, un propriétaire de risque ou un membre de comité doit savoir pour commander une analyse, y participer utilement et en exploiter les résultats.

## Deux approches combinées

La méthode commence par une approche **par conformité** : un **socle de sécurité** issu des référentiels applicables (par exemple le guide d'hygiène informatique de l'ANSSI, les exigences réglementaires et contractuelles). Ce socle traite la plupart des risques courants, accidentels ou opportunistes, sans qu'il soit utile de les analyser un par un.

Elle poursuit avec une approche **par scénarios** : on imagine comment un attaquant motivé s'y prendrait pour atteindre ce qui compte le plus. Les risques ainsi identifiés sont moins nombreux et plus ciblés, ce qui permet de les étudier sérieusement et d'arbitrer les mesures supplémentaires.

## Les cinq ateliers

| Atelier | Question traitée | Ce qui en sort | Qui y participe en général |
|---|---|---|---|
| 1. Cadrage et socle de sécurité | Que protège-t-on, et qu'est-ce qui serait grave ? | Périmètre, valeurs métier, biens supports, événements redoutés et leur gravité, état du socle de sécurité | Direction, métiers, responsable de la sécurité, DSI |
| 2. Sources de risque | Qui pourrait nous attaquer, et pour obtenir quoi ? | Couples source de risque / objectif visé retenus | Métiers, responsable de la sécurité, avec un regard sur la menace |
| 3. Scénarios stratégiques | Par quels chemins, en passant par notre écosystème ? | Cartographie des parties prenantes (fournisseurs, partenaires, clients), scénarios stratégiques et leur gravité, premières mesures sur l'écosystème | Métiers, responsable de la sécurité, architectes |
| 4. Scénarios opérationnels | Concrètement, comment l'attaque se déroulerait-elle ? | Modes opératoires techniques, vraisemblance de chaque scénario | Responsable de la sécurité, DSI, experts techniques |
| 5. Traitement du risque | Que décide-t-on ? | Stratégie de traitement, mesures retenues, risques résiduels, plan d'amélioration continue de la sécurité, cadre de suivi | Direction, métiers, responsable de la sécurité, DSI |

![Les cinq ateliers EBIOS RM avec leur question et leur résultat. Le cycle stratégique reprend toute l'étude, le cycle opérationnel les ateliers 4 et 5](../images/ateliers-ebios-rm.png "Les cinq ateliers et les deux rythmes de mise à jour")

## Où la direction est indispensable

Deux ateliers ne peuvent pas se tenir sans décideurs.

L'**atelier 1** fixe ce qui compte : les valeurs métier et la gravité des événements redoutés. Si la direction n'y participe pas, l'analyse risque de protéger ce que l'informatique juge important plutôt que ce dont l'entreprise dépend.

L'**atelier 5** arbitre : il choisit les mesures, accepte les risques résiduels et engage des moyens. C'est l'occasion pour les organes de direction d'approuver les mesures de gestion des risques, comme le demande NIS2.

Entre les deux, la direction n'a pas à assister aux ateliers techniques, mais elle doit s'assurer que les métiers et les fournisseurs critiques y sont représentés.

## Deux rythmes de mise à jour

La méthode distingue un **cycle stratégique**, qui revoit le cadrage, la menace et les scénarios stratégiques à un rythme pluriannuel, et un **cycle opérationnel**, plus fréquent, qui actualise les scénarios techniques et le suivi des mesures. Le guide de l'ANSSI donne des ordres de grandeur pour ces deux rythmes ; l'essentiel est de les fixer dès le départ et de déclencher une revue en cas de changement important.

:::a-faire Vérification
Citer les rythmes indicatifs des cycles stratégique et opérationnel et les ateliers que chacun reprend, tels qu'ils figurent dans la version en vigueur du guide EBIOS Risk Manager, avec le lien vers la page de l'ANSSI. Contrôler que le schéma ci-dessus y correspond.
:::

## Ce que le décideur doit demander à la fin

- la liste des risques résiduels, avec leur niveau et leur propriétaire ;
- les mesures proposées, leur coût, leur échéance et le risque qu'elles réduisent ;
- les risques qu'on lui demande d'accepter, et pourquoi ;
- le calendrier de suivi et la date de la prochaine revue.

Un rapport qui se termine par une liste de vulnérabilités techniques, sans décision à prendre, n'a pas rempli son rôle.

:::a-faire Lien vers l'approfondissement
Quand l'approfondissement « EBIOS RM en pratique » et l'outil EBIOS RM Studio seront disponibles dans NormaPrep, ajouter ici un renvoi vers eux.
:::

:::retenir
EBIOS Risk Manager combine un socle de sécurité (conformité) et des scénarios d'attaque ciblés. Sur ses cinq ateliers, la direction est indispensable au premier, qui fixe ce qui compte, et au dernier, qui décide du traitement et accepte les risques résiduels.
:::
