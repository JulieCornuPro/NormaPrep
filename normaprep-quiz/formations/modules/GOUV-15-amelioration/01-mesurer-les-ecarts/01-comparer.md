---
ref: GOUV-15-01-01
titre: Comparer ce qui est à ce qui devrait être
validation: lu
clauses: ["ISO 27001 §4.3", "ISO 27001 §6.1.3", "NIS2 art. 21"]
---

La PME de logistique commence sa deuxième année de programme. La direction vise le certificat ISO 27001 en année 3 et pose la question que tout le monde attend : « Combien nous manque-t-il ? » La DSI répond : « Pas grand-chose. » La directrice commerciale répond : « Tout, je crois. » Personne n'a regardé.

## Une cible, un constat, une distance

L'**analyse des écarts** (*gap analysis*) compare une situation constatée à une situation attendue, exigence par exigence. GOUV-04 en donne une version simple pour bâtir la stratégie. Ici, il s'agit de couvrir un référentiel entier.

Quatre choix se font avant de commencer.

| Choix | Dans la PME |
|---|---|
| La cible | ISO 27001 : les clauses 4 à 10, puis les 93 mesures de l'annexe A |
| Le périmètre | L'activité logistique du siège et de l'entrepôt actuel |
| Le niveau de preuve | Un document ou un extrait daté pour chaque « en place » |
| Les personnes | Le RSSI interroge, les équipes montrent, un responsable métier relit |

Sans périmètre écrit, la discussion reviendra à chaque ligne : « Et le futur entrepôt, on le compte ? »

## Regarder trois choses

Une exigence se vérifie sous trois angles. L'un d'eux manque souvent.

- **Les personnes.** Savent-elles quoi faire, et quelqu'un prend-il le relais en leur absence ?
- **Les pratiques.** La façon de faire est-elle connue, suivie, et laisse-t-elle une trace ?
- **Les outils.** Sont-ils présents, réglés et utilisés ?

La PME possède un outil de gestion des mots de passe. Onze personnes sur trente l'utilisent, car personne ne l'a présenté aux autres. L'outil est bien là, et l'écart aussi.

## Quatre réponses suffisent

| Statut | On l'emploie quand | Preuve attendue |
|---|---|---|
| En place | Le résultat est constaté sur tout le périmètre | Extrait daté, compte rendu, essai |
| Partiel | Une partie du périmètre ou de l'année manque | La même, avec ce qui manque |
| Absent | Rien, ou seulement une intention | Aucune |
| Sans objet | L'exigence ne s'applique pas chez nous | La justification écrite |

Les pourcentages du type « fait à 65 % » donnent lieu à de longs débats. Une phrase décrivant ce qui manque rend davantage service.

:::exemple Le résultat de la PME
Sur les 93 mesures de l'annexe A : 41 en place, 27 partielles, 17 absentes et 8 sans objet. Le travail a pris neuf jours, répartis sur six semaines.

Avant l'exercice, la DSI pensait que 70 mesures étaient en place. L'essentiel de la différence tient à la preuve : on le faisait, sans pouvoir le montrer.
:::

« Sans objet » mérite une relecture. La PME écarte les mesures sur le développement de logiciels, puisqu'elle n'en développe pas. Elle avait aussi écarté le travail à distance, jusqu'à ce que la directrice commerciale rappelle ses deux jours par semaine à la maison.

## Un écart n'est pas toujours un risque

Il manque une procédure écrite pour une tâche qu'une équipe stable réalise bien : l'écart existe, le danger est faible. À l'inverse, une exigence cochée partout peut laisser passer une menace que le référentiel ne prévoit pas. L'analyse des écarts complète l'appréciation des risques de GOUV-08, qui reste nécessaire.

[Télécharger l'analyse des écarts et de la maturité](../documents/analyse-des-ecarts.xlsx)

:::retenir
Fixez la cible, le périmètre, le niveau de preuve et les personnes avant de commencer. Regardez les personnes, les pratiques et les outils. Quatre statuts suffisent, avec une phrase sur ce qui manque. Un écart se lit ensuite à la lumière du risque.
:::
