---
ref: GOUV-12-02-01
titre: Les clauses qui comptent
validation: lu
clauses: ["ISO 27001 A.5.20", "ISO 27001 A.5.23"]
---

« Le prestataire s'engage à mettre en œuvre une sécurité conforme à l'état de l'art et à informer le client dans les meilleurs délais. » Le jour de l'attaque, l'hébergeur prévient au bout de neuf jours. Pour lui, c'était dans les meilleurs délais. Le contrat ne permet pas de le contredire.

## Écrire ce que l'on pourra vérifier

| Sujet | Formule faible | Formule utile |
|---|---|---|
| Incident | « Dans les meilleurs délais » | « Au plus tard 24 heures après la découverte, au numéro indiqué en annexe » |
| Sauvegarde | « Régulières » | « Chaque nuit, conservées 30 jours, restauration testée deux fois par an, résultat transmis » |
| Reprise | « Au plus vite » | « Service rétabli en moins de 24 heures, avec au plus 4 heures de données perdues » |
| Sous-traitants | « Peut faire appel à des tiers » | « Liste en annexe, préavis de 30 jours avant tout changement, droit d'opposition » |
| Audit | « Coopère de bonne foi » | « Remet chaque année un rapport indépendant ; audit possible une fois par an, préavis de 30 jours » |
| Fin de contrat | « Restitue les données » | « Exportation complète dans un format ouvert sous 30 jours, puis effacement attesté » |

Ajoutez deux protections : ce qui se passe quand l'engagement n'est pas tenu, et le droit de partir après un manquement grave.

[Télécharger les clauses types de sécurité](../documents/clauses-de-securite.docx)

:::attention
Ces formules sont des bases de discussion. Un juriste doit les adapter au contrat, au droit applicable et au rapport de force.
:::

## Comprendre un pourcentage

Le **niveau de service** (*service level agreement*, SLA) fixe des objectifs mesurables. La disponibilité y figure en pourcentage, et ce chiffre rassure plus qu'il n'informe.

| Disponibilité promise | Arrêt permis par mois | Arrêt permis par an |
|---|---|---|
| 99 % | 7 h 18 | 3 jours et 16 heures |
| 99,5 % | 3 h 39 | 1 jour et 20 heures |
| 99,9 % | 44 minutes | 8 h 46 |
| 99,99 % | 4 minutes | 53 minutes |

La PME s'est fixé une limite d'une journée d'arrêt. Avec 99,5 % mesurés sur l'année, une panne de 43 heures d'affilée respecterait le contrat. Elle demande donc une mesure mensuelle, et une durée maximale pour chaque interruption.

Lisez aussi les exclusions. La maintenance programmée compte-t-elle ? Et une panne chez le sous-traitant ?

## Ce qu'une pénalité ne répare pas

En cas de manquement, le prestataire rembourse souvent une partie de l'abonnement. Pour un service à 900 € par mois, 10 % représentent 90 €. Une journée sans expédition coûte à la PME environ 10 000 €, et la deuxième davantage. La pénalité incite le fournisseur, elle n'assure pas le client. Le plan de secours reste nécessaire.

:::retenir
Une clause utile contient un délai, une fréquence ou une preuve. Traduisez les pourcentages en heures et comparez-les à ce que votre activité supporte. Prévoyez les conséquences d'un manquement et la fin du contrat.
:::
