---
ref: GOUV-05-02-03
titre: "Siège et filiales : descendante, ascendante ou hybride ?"
validation: lu
---

Dès qu'une organisation compte plusieurs entités (filiales, établissements, pays), une question se pose : qui écrit la politique ? Trois approches existent, et elles concernent aussi une organisation unique, entre la direction et ses grands services.

## Les trois approches

| Approche | Principe | Avantage | Limite |
|---|---|---|---|
| Descendante (Top-Down) | Le siège rédige les règles, toutes les entités les appliquent | Cohérence, audits comparables, une seule référence | Ignore les contraintes locales : lois du pays, réglementation sectorielle, réalités du terrain |
| Ascendante (Bottom-Up) | Chaque entité écrit sa propre politique | Adaptation fine au contexte local | Niveaux de protection disparates, failles entre entités, aucune vision d'ensemble |
| Hybride | Le siège fixe un socle commun, chaque entité le complète | Cohérence du socle et adaptation locale | Demande une coordination et une tenue à jour régulières |

La plupart des groupes retiennent l'approche hybride, avec une règle simple : **une entité peut renforcer le socle commun, jamais l'affaiblir**.

:::a-faire Schéma
Un bloc central « socle groupe » partagé par trois entités, chacune avec son propre complément : « filiale française, entité essentielle NIS2 », « filiale de services financiers, DORA », « filiale hors UE, loi locale ». Montrer que les compléments ajoutent des exigences sans en retirer.
:::

## Pourquoi le local doit pouvoir renforcer

Les obligations ne sont pas les mêmes partout dans un groupe. Une filiale peut être une entité essentielle au sens de NIS2 alors que le reste du groupe ne l'est pas. Une société de services financiers relève de DORA, qui fixe ses propres exigences sur la gestion des risques informatiques et des prestataires. Une entité hors de l'Union européenne doit respecter une loi nationale qui peut entrer en conflit avec les règles européennes.

Si la politique du siège ne laisse aucune place à ces exigences, l'entité concernée se retrouve en défaut vis-à-vis de son régulateur tout en respectant à la lettre la règle du groupe.

## Pourquoi il ne doit pas affaiblir

À l'inverse, une entité qui allège le socle commun ouvre une porte dans tout le groupe : les réseaux et les annuaires sont souvent partagés, et un attaquant entré par la filiale la moins protégée peut atteindre les autres. Lors d'une fusion ou d'une acquisition, ces écarts deviennent aussi une source de risque difficile à mesurer.

## Organiser l'approche hybride

- Le siège publie le socle commun et désigne, pour chaque entité, un responsable de sa déclinaison locale.
- Chaque entité tient à jour la liste de ses compléments et de leur origine (loi, régulateur, contrat).
- Une **matrice de correspondance** relie chaque exigence du socle à sa déclinaison locale, ce qui facilite les audits.
- Toute demande de s'écarter du socle à la baisse suit le processus de dérogation du groupe, avec une décision prise au niveau du groupe.

:::retenir
Dans un groupe, la réponse attendue est presque toujours l'approche hybride : un socle commun fixé par le siège, que chaque entité complète selon ses obligations, sans jamais l'affaiblir.
:::
