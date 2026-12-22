---
ref: GOUV-05-03-02
titre: Exceptions et dérogations
validation: lu
---

Aucune politique ne prévoit toutes les situations. Une application ancienne ne supporte pas l'authentification multifacteur ; un fournisseur unique impose un mode d'échange de fichiers non chiffré ; un projet urgent ne peut pas attendre l'audit de sécurité. Refuser toute exception pousse les équipes à contourner la règle sans le dire. Les accorder sans cadre vide la politique de son sens.

La solution est un **processus de dérogation** formel, annoncé dans la politique elle-même.

## Le circuit d'une dérogation

1. **La demande, par écrit.** Le demandeur précise l'exigence concernée, le périmètre (quel système, quelles personnes), le motif, la durée souhaitée et les mesures qu'il propose pour limiter le risque.
2. **L'analyse du risque.** Le responsable de la sécurité évalue ce que l'écart expose, et si des mesures compensatoires réduisent ce risque à un niveau acceptable. Par exemple, une application qui ne peut pas être corrigée est isolée sur un segment réseau dédié, et ses accès sont restreints et surveillés.
3. **La décision.** Accorder une dérogation, c'est accepter un risque. La décision revient donc au **propriétaire du risque** (en général le responsable métier du système concerné), dans la limite de ce que la politique lui délègue. Au-delà d'un certain niveau de risque, elle remonte à la direction, qui a approuvé la politique. Le responsable de la sécurité éclaire la décision ; il ne l'endosse pas à la place du métier. Dans tous les cas, le demandeur ne peut pas approuver sa propre dérogation.
4. **L'enregistrement.** La dérogation entre dans un registre, avec sa date d'expiration.
5. **La revue.** À l'échéance, on la lève, on la renouvelle après une nouvelle analyse, ou on corrige enfin la situation. Une dérogation expirée et non renouvelée ne vaut plus rien : l'activité concernée se met en conformité, est restreinte ou s'arrête.

![Demande écrite, analyse du risque, décision, enregistrement, revue à l'échéance. Un renouvellement repasse par l'analyse ; une dérogation terminée ou non renouvelée rend la règle applicable de nouveau](../images/circuit-derogation.png "Le circuit d'une dérogation")

## Le registre des dérogations

Le registre donne une vue d'ensemble des écarts acceptés. Pour chaque dérogation : l'exigence concernée, le périmètre, le motif, le risque évalué, les mesures compensatoires, le décideur, la date de la décision et la date d'expiration.

[Télécharger le modèle de registre des dérogations](../documents/registre-derogations.xlsx)

Bien tenu, il apprend beaucoup :

- des dérogations **expirées et jamais revues** indiquent que le processus n'est pas suivi ;
- de nombreuses dérogations sur la **même exigence** signalent souvent une règle irréaliste, qu'il faut revoir plutôt que de continuer à y déroger ;
- une dérogation accordée **sans mesure compensatoire** mérite une attention particulière lors de la revue.

:::attention
Une dérogation n'est jamais permanente. Sans date d'expiration, un écart temporaire devient la règle sans que personne l'ait décidé.
:::

:::retenir
Une dérogation est une acceptation de risque : demandée par écrit, analysée, décidée par le propriétaire du risque au bon niveau, assortie si possible de mesures compensatoires, enregistrée et limitée dans le temps.
:::
