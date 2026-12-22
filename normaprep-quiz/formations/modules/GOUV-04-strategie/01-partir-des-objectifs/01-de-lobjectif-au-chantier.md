---
ref: GOUV-04-01-01
titre: De l'objectif au chantier de sécurité
validation: lu
clauses: ["ISO 27014", "ISO 27001 §5.1", "ISO 27001 §6.2"]
---

Deux RSSI présentent leur stratégie. Le premier annonce un nouveau pare-feu, un outil de détection et une campagne de sensibilisation. Le second commence ainsi : « L'entreprise veut livrer ses clients en 24 heures et ouvrir un entrepôt dans deux ans. Voici ce qui pourrait l'en empêcher, et ce que je propose. »

Leurs listes de projets se ressemblent peut-être. Mais devant la première, la direction ne peut juger que le prix.

## Ce qu'est une stratégie de sécurité

Une **stratégie de sécurité** dit où l'organisation veut arriver, dans quel ordre et avec quels moyens, sur deux à cinq ans. Elle se place entre deux documents que l'on confond parfois avec elle.

| Document | Ce qu'il dit | Exemple dans la PME de logistique |
|---|---|---|
| Politique de sécurité | Les règles et les engagements qui s'appliquent à tous | « Tout accès à distance est protégé par un second facteur » |
| Stratégie de sécurité | Les priorités et l'ordre des chantiers | « D'abord garantir la reprise des expéditions, ensuite répondre aux exigences des grands clients » |
| Plan d'action | Le détail de l'année : tâches, dates, responsables | « Tester la restauration complète avant le 3 octobre » |

## Descendre en quatre marches

La PME s'est fixé trois objectifs pour les trois prochaines années : livrer en 24 heures, gagner deux grands clients de l'agroalimentaire, ouvrir un second entrepôt. Prenons le premier.

1. **L'objectif** : livrer toutes les commandes en 24 heures.
2. **L'activité dont il dépend** : la préparation des expéditions, qui repose sur une seule application.
3. **Ce qui pourrait la compromettre** : un rançongiciel arrête l'application pendant quatre jours.
4. **Le chantier de sécurité** : des sauvegardes isolées et testées, pour redémarrer en moins d'une journée.

![Animation : l'objectif de livrer en 24 heures mène à l'activité d'expédition, puis au risque d'arrêt de quatre jours, puis au chantier de sauvegarde. Une flèche remonte du chantier vers l'objectif](../images/de-lobjectif-au-chantier.gif "Descendre pour trouver le chantier, remonter pour le justifier")

La chaîne se lit dans les deux sens. En descendant, on trouve les chantiers. En remontant, on justifie une dépense : « nous testons les sauvegardes pour tenir la promesse des 24 heures ».

## La sécurité peut ouvrir des portes

Les grands clients de l'agroalimentaire envoient un questionnaire de sécurité avant de signer. Une entreprise qui sait y répondre, preuves à l'appui, reste dans la course. Dans ce cas, la sécurité aide à atteindre un objectif commercial, en plus de protéger l'existant.

C'est le sens de l'**alignement stratégique**, présenté dans GOUV-01 : chaque chantier soutient un objectif ou répond à une obligation. L'ISO 27001 le demande à la direction, qui doit établir une politique et des objectifs de sécurité compatibles avec l'orientation de l'organisation (clause 5.1).

:::attention
Certains chantiers ne servent aucun objectif visible, comme le remplacement d'un système que l'éditeur ne maintient plus. Reliez-les au risque qu'ils évitent. S'ils ne se rattachent ni à un objectif, ni à une obligation, ni à un risque, ils n'ont pas leur place dans la stratégie.
:::

:::retenir
La stratégie de sécurité part des objectifs de l'entreprise : quelle activité les porte, qu'est-ce qui pourrait la compromettre, quel chantier y répond ? La même chaîne, lue à l'envers, justifie chaque dépense.
:::
