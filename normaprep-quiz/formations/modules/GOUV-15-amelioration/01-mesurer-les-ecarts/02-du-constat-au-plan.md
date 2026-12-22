---
ref: GOUV-15-01-02
titre: Choisir quoi corriger d'abord
validation: lu
clauses: ["ISO 27001 §6.1.3", "ISO 27001 §6.2", "NIS2 art. 21"]
---

Quarante-quatre écarts, un RSSI présent deux jours par semaine. Le consultant d'une entreprise voisine propose de les traiter dans l'ordre de la norme, du premier au dernier. À ce rythme, les sauvegardes arriveraient en année 4.

## Deux questions par écart

1. **Que risque-t-on si l'on ne fait rien ?** Reprenez l'échelle de votre registre des risques.
2. **Combien de travail faut-il ?** Comptez en jours, avec ceux qui le feront.

![Six écarts placés selon le risque et le nombre de jours : comptes de partants, copies isolées, inventaire des logiciels et accueil des visiteurs cette année ; journaux et archives papier plus tard](../images/quoi-corriger-dabord.png "Six écarts de la PME")

| Écart | Risque | Jours du RSSI | Décision |
|---|---|---|---|
| Comptes de partants encore ouverts | Élevé | 3 | Janvier |
| Deux applications sans copie isolée | Élevé | 12 | Projet, avant fin mars |
| Inventaire des logiciels incomplet | Moyen | 4 | Avril |
| Accueil des visiteurs non écrit | Faible | 1 | Quand l'occasion se présente |
| Journaux conservés sept jours seulement | Moyen | 10 | Année 3, avec la surveillance étendue |
| Archives papier non classées | Faible | 15 | Accepté ; réexamen dans un an |

Les quatre premiers demandent 20 jours. Le RSSI dispose de 28 jours de projets cette année. Il garde les 8 autres pour préparer l'audit interne.

## Quand l'ordre change

Le risque et le travail donnent une première liste. Trois raisons la bousculent.

- **Une obligation avec une date.** Un texte ou un contrat fixe un délai : l'écart remonte, même si le risque paraît moyen.
- **Une dépendance.** Classer les documents suppose de les avoir inventoriés.
- **Un regroupement.** Neuf écarts parlent d'un document manquant sur les accès. Une seule règle bien écrite en ferme peut-être sept.

Pour une entité soumise à NIS2, l'article 21 demande de corriger sans retard injustifié les mesures dont on constate l'insuffisance. Un écart important connu depuis deux ans, sans action ni décision, devient difficile à défendre.

## Un plan que l'on peut suivre

Chaque action a un responsable unique, une date, un résultat vérifiable et une preuve attendue. « Améliorer la gestion des accès » n'a pas de fin. « Fermer les comptes le jour du départ, contrôle mensuel à l'appui, à partir du 1er février » en a une.

Les écarts acceptés figurent dans le même plan, avec le nom de la personne qui a décidé. Un écart qui disparaît du tableau reviendra dans le rapport de l'auditeur.

## Le présenter

À l'équipe technique, donnez la liste complète. À la direction, une page : le nombre d'écarts, les trois qui l'exposent le plus, ce que vous faites cette année et ce que vous laissez pour plus tard. Dites dans quel ordre et pourquoi. La question suivante sera : « Et si nous ajoutions dix jours ? » Préparez la réponse.

:::attention
Un taux de conformité global, comme « 48 % », attire l'œil et renseigne peu. Fermer dix petits écarts le fait grimper pendant que les deux plus dangereux restent ouverts. Si on vous le demande, donnez-le avec le nombre d'écarts à risque élevé.
:::

:::retenir
Classez les écarts selon le risque, puis selon le travail. Une obligation datée, une dépendance ou un regroupement peuvent changer l'ordre. Le plan tient dans les jours disponibles et garde la trace des écarts acceptés.
:::
