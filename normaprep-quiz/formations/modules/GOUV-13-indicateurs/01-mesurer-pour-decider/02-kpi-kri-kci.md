---
ref: GOUV-13-01-02
titre: KPI, KRI, KCI
validation: lu
clauses: ["ISO 27001 §6.2", "ISO 27001 §9.1"]
---

Au même comité, trois personnes parlent des sauvegardes. La DSI dit que tout va bien : les copies ont réussi chaque nuit. Le directeur des opérations s'inquiète : deux applications sur cinq ne sont pas couvertes. Le RSSI annonce que le dernier essai a pris vingt heures. Tous ont raison, et ils ne mesurent pas la même chose.

## Trois questions différentes

| Famille | Question | Pour les sauvegardes |
|---|---|---|
| **KCI**, indicateur de contrôle (*key control indicator*) | La mesure fonctionne-t-elle ? | Nuits où la copie a réussi et a été vérifiée |
| **KRI**, indicateur de risque (*key risk indicator*) | Le risque est-il en train de monter ? | Applications essentielles sans copie isolée |
| **KPI**, indicateur de performance (*key performance indicator*) | L'objectif est-il atteint ? | Temps réel de remise en service, comparé aux 24 heures visées |

![Trois indicateurs sur les sauvegardes : 30 nuits réussies sur 30, 2 applications sur 5 sans copie isolée, 20 heures pour redémarrer avec un objectif de 24 heures](../images/trois-indicateurs.png "Un même sujet, trois réponses")

Les trois ensemble racontent une situation : la mesure marche, l'objectif est tenu pour ce qui est couvert, et il reste un trou. Un seul des trois aurait trompé le comité.

## Avant ou après ?

Un indicateur **avancé** (*leading*) prévient. Un indicateur **retardé** (*lagging*) constate.

- *Avancé :* des comptes d'administration sans second facteur annoncent une intrusion plus facile.
- *Retardé :* le nombre d'heures d'arrêt de l'année dit ce que l'on a déjà subi.

Gardez les deux. Les premiers laissent le temps d'agir ; les seconds vérifient que les premiers mesuraient la bonne chose. Si tous vos signaux avancés restent au vert et que les incidents augmentent, il faut changer de signaux.

GOUV-08 présente les indicateurs de risque et leur place dans le registre.

## Deux sigles de plus

- Le **KGI** (*key goal indicator*) indique si un objectif final est atteint : « certification obtenue avant décembre ». Il se lit une fois.
- Le **facteur clé de succès** (*critical success factor*, CSF) est une condition sans laquelle l'objectif échouera : « un remplaçant du RSSI est nommé ». Ce n'est pas un chiffre, mais on en suit l'état.

## Ne vous battez pas pour l'étiquette

« Jours depuis le dernier test de restauration » peut servir de KCI ou de KRI, selon la personne qui le lit. Les définitions varient aussi d'un livre à l'autre. Pendant un examen, retenez les trois questions du tableau. Au travail, demandez surtout ce que l'on fera du chiffre.

:::retenir
Le KCI vérifie une mesure, le KRI prévient d'un risque, le KPI compare à un objectif. Combinez-les sur les sujets importants, avec des indicateurs avancés pour agir et des indicateurs retardés pour vérifier.
:::
