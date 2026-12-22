---
ref: GOUV-09-03-02
titre: Évaluer avec des preuves
validation: lu
clauses: ["ISO 27001 §9.1", "ISO 27001 §9.2", "NIS2 art. 21"]
---

« Tous les postes sont chiffrés ? » « Oui, tous. » Le technicien est sincère. Il a chiffré les 210 postes de la liste. Neuf ordinateurs achetés directement par le service commercial n'y figurent pas.

## Conception, puis fonctionnement

GOUV-03 propose trois vérifications rapides. Une évaluation plus complète sépare deux questions que les auditeurs distinguent toujours.

- **La conception** : si on l'applique comme prévu, la mesure atteint-elle son objectif ? On lit la règle et on cherche les cas oubliés.
- **Le fonctionnement** : a-t-elle été appliquée pendant toute la période, à chaque fois ? On examine des cas réels.

Commencez par la conception. Il est inutile de compter les applications d'une règle qui ne protège de rien.

## Ce que vaut une preuve

| Preuve | Solidité | Pourquoi |
|---|---|---|
| Une personne affirme que c'est fait | Faible | Elle peut se tromper ou parler de la règle au lieu de la réalité |
| Un document décrit la procédure | Faible | Il dit ce qui devrait se passer |
| Une capture d'écran fournie par l'équipe | Moyenne | Elle montre un moment, sur un poste choisi |
| Un extrait du système, daté, que vous avez vu produire | Forte | Il vient de la source |
| Vous refaites le test vous-même | Très forte | Vous constatez le résultat |

Demandez toujours d'où vient la liste. Pour les postes chiffrés, l'évaluateur a comparé deux sources indépendantes : l'outil de gestion du parc et les factures d'achat de l'année. L'écart est apparu en dix minutes.

## Choisir un échantillon

On ne peut pas vérifier 400 départs de salariés. On en tire quelques-uns, au hasard, dans la liste complète, et sur toute la période. Laisser l'équipe choisir les dossiers donnerait les plus beaux.

Le nombre dépend du risque et de la fréquence de la mesure. Pour une mesure mensuelle, regardez deux ou trois mois. Pour une mesure quotidienne, une vingtaine de cas donnent déjà une bonne idée. Un audit de certification ou un commissaire aux comptes applique ses propres règles.

## Quatre conclusions possibles

| Conclusion | Ce que cela signifie | Exemple |
|---|---|---|
| Efficace | L'objectif est atteint sur tout le périmètre | 42 comptes sur 42 ont un second facteur |
| Partielle | La mesure fonctionne, mais pas partout | 40 sur 42 : il manque deux prestataires |
| Sous condition | Elle protège sauf dans certaines situations | La règle est levée pendant les maintenances |
| Inefficace | L'objectif n'est pas atteint | La sauvegarde existe, la restauration échoue |

Écrivez la conclusion avec son effet sur le risque. « Partielle : deux comptes de prestataires restent ouverts avec un simple mot de passe, le risque R1 garde donc sa vraisemblance initiale. » La direction comprend ce qui est en jeu.

[Télécharger la fiche d'évaluation d'une mesure](../documents/evaluation-dune-mesure.docx)

## Qui évalue ?

L'équipe qui exploite la mesure peut faire une première vérification. Pour un jugement fiable, une autre personne doit regarder. L'ISO 27001 demande que les audits internes soient menés de façon objective et impartiale (clause 9.2). Dans une petite entreprise, on peut échanger avec une société amie : chacun évalue l'autre, avec un engagement de confidentialité.

:::a-faire Exemple vécu
Ajouter une évaluation réelle (anonymisée) où la preuve a contredit ce que tout le monde croyait.
:::

:::retenir
Vérifiez la conception, puis le fonctionnement. Préférez un extrait daté du système à une affirmation, contrôlez que la liste est complète et tirez vous-même l'échantillon. Concluez en disant ce que cela change pour le risque.
:::
