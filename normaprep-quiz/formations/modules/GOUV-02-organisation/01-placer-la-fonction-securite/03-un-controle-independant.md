---
ref: GOUV-02-01-03
titre: Faire, encadrer, contrôler
validation: lu
clauses: ["ISO 27001 §9.2", "ISO 27001 A.5.3", "DORA art. 6"]
---

Le responsable informatique de la PME annonce que tous les comptes des salariés partis ont été supprimés. C'est lui qui les supprime, et lui qui établit le rapport. Un cabinet externe compare pourtant la liste des départs et celle des comptes : onze restent actifs, tous créés dans une application que l'informatique ne gère pas et que son rapport ignorait.

## Le modèle des trois lignes

Les métiers de l'audit et du contrôle interne décrivent cette répartition avec le **modèle des trois lignes**, publié par l'Institut des auditeurs internes (IIA).

| Ligne | Rôle | Exemple sur les comptes d'accès |
|---|---|---|
| Première ligne : les équipes et leurs responsables | Font le travail et gèrent les risques qui vont avec | L'informatique et les responsables d'application créent et suppriment les comptes |
| Deuxième ligne : RSSI, risques, conformité | Fixe les règles, aide à les appliquer, en suit le respect | Le RSSI écrit la règle « suppression sous 24 heures » et suit un indicateur mensuel |
| Troisième ligne : audit interne | Vérifie les deux premières et rend compte à l'organe de gouvernance | Le cabinet externe compare les départs et les comptes actifs |

![Les trois lignes : les équipes font, le RSSI encadre, l'audit interne vérifie les deux et rend compte directement à l'organe de gouvernance](../images/trois-lignes.png "Le modèle des trois lignes")

Pour les entités financières, DORA (article 6) demande cette séparation entre gestion du risque informatique, contrôle et audit interne, selon ce modèle ou un modèle équivalent.

## À qui l'audit rend compte

Si le responsable de l'audit dépend uniquement du directeur général, un constat gênant peut être adouci avant d'arriver au conseil d'administration. L'audit interne rend donc compte directement au conseil ou à son comité d'audit, quand il existe. Dans une PME sans conseil, le rapport complet est remis aux associés, et pas seulement sa synthèse.

L'ISO 27001 (clause 9.2) exige des audits internes conduits par des auditeurs choisis pour garantir l'objectivité et l'impartialité. Le RSSI qui a construit le système de management n'est donc pas la bonne personne pour l'auditer.

## La même idée, au quotidien

La **séparation des tâches** applique ce principe aux gestes courants : la personne qui demande un accès n'est pas celle qui l'accorde, et celle qui développe une application n'est pas seule à autoriser sa mise en service. L'ISO 27001 la prévoit dans sa mesure A.5.3.

Une équipe de trois personnes ne peut pas tout séparer. Elle compense : une seconde personne relit les actions sensibles, les journaux sont conservés hors de portée des administrateurs, un responsable métier valide la liste des accès deux fois par an.

:::attention
Un RSSI qui configure lui-même les pare-feu, écrit la règle et mesure sa bonne application cumule les deux premières lignes. C'est fréquent dans les petites structures. Dites-le, et prévoyez un contrôle externe sur ces points précis.
:::

:::retenir
Les équipes font, le RSSI encadre, l'audit vérifie et rend compte à l'organe de gouvernance. Personne ne contrôle seul son propre travail ; quand l'effectif ne permet pas de séparer les tâches, on compense par une relecture ou un regard externe.
:::
