---
ref: GOUV-03-03-02
titre: Une mesure tient-elle ses promesses ?
validation: lu
clauses: ["ISO 27002", "NIS2 art. 21"]
---

L'alarme incendie de l'entrepôt est aux normes. Elle est reliée à un téléphone que plus personne ne consulte depuis le dernier déménagement. Sur la liste des mesures, la case est cochée.

Un risque résiduel n'est crédible que si les mesures fonctionnent. Il faut donc savoir ce que l'on attend de chacune, puis vérifier.

## À quel moment la mesure agit

L'ISO/IEC 27002, qui détaille les mesures de l'annexe A de l'ISO 27001, les range selon leur effet : préventif, détectif ou correctif.

| Type | Son rôle | Face à un rançongiciel | Face à un tarif envoyé par erreur |
|---|---|---|---|
| Préventive | Éviter que l'événement se produise | Second facteur sur les accès à distance | Message de confirmation avant tout envoi externe |
| Détective | S'en apercevoir vite | Alerte sur un chiffrement massif de fichiers | Signalement par le salarié, sans crainte d'une sanction |
| Corrective | Limiter les dégâts et réparer | Sauvegardes isolées, plan de redémarrage | Demande de suppression, appel au client concerné |

![Une ligne de temps : la mesure préventive agit avant l'événement, la mesure détective pendant, la mesure corrective après](../images/prevenir-detecter-corriger.png "Trois moments pour agir")

Beaucoup d'organisations dépensent surtout pour prévenir. Si l'attaque passe malgré tout, elles la découvrent tard et improvisent la suite. Sur un risque élevé, vérifiez que les trois colonnes sont remplies.

## Trois vérifications

Pour chaque mesure importante, posez ces questions dans l'ordre.

1. **Est-elle bien conçue ?** Une sauvegarde branchée en permanence sur le réseau sera chiffrée avec le reste.
2. **Est-elle appliquée partout où il le faut ?** Le second facteur protège quarante comptes sur quarante-deux. Les deux derniers appartiennent à des prestataires.
3. **En a-t-on la preuve ?** Le dernier test de restauration est daté, son résultat est écrit : vingt heures pour tout remettre en service, pour un objectif de vingt-quatre.

Une réponse négative à l'une des trois ramène le risque vers son niveau initial. Dans le deuxième cas, l'attaquant n'a besoin que des deux comptes oubliés.

:::exemple Deux réponses au même directeur
« Oui, nous avons des sauvegardes. »

« Oui. Elles sont isolées du réseau et couvrent les cinq applications essentielles. Le test du 3 octobre a tout restauré en vingt heures. Il manque la messagerie, prévue en janvier. »
:::

La seconde réponse contient une mauvaise nouvelle, et c'est elle qui permet de décider.

## Ce que demandent les textes

NIS2 inclut dans les mesures exigées des entités concernées des politiques et des procédures pour évaluer l'efficacité des mesures de gestion des risques (article 21). L'ISO 27001 demande de surveiller, de mesurer et d'évaluer les performances de la sécurité (clause 9.1).

:::retenir
Une mesure prévient, détecte ou corrige ; un risque élevé demande les trois. Avant de baisser une note de risque, vérifiez que la mesure est bien conçue, appliquée partout et prouvée par un test récent.
:::
