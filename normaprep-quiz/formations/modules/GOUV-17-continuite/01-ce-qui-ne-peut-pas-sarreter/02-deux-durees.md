---
ref: GOUV-17-01-02
titre: Combien de temps, combien de données ?
validation: lu
clauses: ["ISO 22301 §8.2", "ISO 27001 A.5.30", "ISO 27001 A.8.13"]
---

« Nous redémarrons en quinze heures. » La direction de la PME est satisfaite, jusqu'à la question du directeur des opérations : « Avec quelles commandes ? » Celles de la veille au soir. Si la panne tombe à 16 heures, toute la journée est à ressaisir, à partir de courriels et de souvenirs.

## Deux objectifs séparés

![La panne survient à 16 heures. En arrière, la dernière copie date de 12 heures : quatre heures de données perdues. En avant, le service reprend à 8 heures le lendemain : seize heures d'arrêt](../images/deux-durees.png "En arrière les données, en avant le temps")

- L'**objectif de point de reprise** (*recovery point objective*, RPO) regarde en arrière. Combien d'heures de données acceptons-nous de perdre ? Il fixe le rythme des copies. En français, on parle aussi de perte de données maximale admissible (PDMA).
- L'**objectif de temps de reprise** (*recovery time objective*, RTO) regarde en avant. En combien de temps voulons-nous reprendre ? Il fixe les moyens de secours.

Les deux sont indépendants. On peut redémarrer vite avec de vieilles données, ou lentement sans rien perdre.

## La limite à ne pas dépasser

L'analyse d'impact a donné une troisième durée : celle après laquelle le dommage devient inacceptable. On l'appelle **durée maximale d'interruption admissible** (DMIA), ou *maximum tolerable period of disruption* (MTPD). Certains documents français donnent à la DMIA le sens du RTO : vérifiez la définition avant de comparer deux plans.

L'objectif de reprise doit être plus court, avec une marge. La restauration prendra plus longtemps un dimanche, avec un remplaçant.

| Activité | Limite | Objectif de reprise (RTO) | Données perdues au plus (RPO) |
|---|---|---|---|
| Suivi des températures | 2 h | 30 min, relevé à la main | 15 min |
| Expéditions | 24 h | 16 h | 4 h |
| Paie | 3 jours | 2 jours | 24 h |
| Facturation | 5 jours | 3 jours | 24 h |

Pour les expéditions, la PME copiait ses données une fois par nuit. Elle risquait donc de perdre une journée entière. Elle est passée à une copie toutes les quatre heures, pour 90 € par mois.

## Reprendre à moitié

Une activité peut redémarrer à petite allure. Le **niveau minimal** décrit ce qui suffit au début : 25 camions sur 40, les clients de produits frais d'abord. Sans ce choix, l'équipe attendra que tout fonctionne pour rouvrir.

Fixez aussi la durée pendant laquelle ce régime est supportable. Écrire des feuilles de route à la main passe pendant deux jours. Au cinquième, les erreurs s'accumulent.

## Plus court coûte plus cher

Passer de 16 heures à une heure demanderait à la PME un second système toujours prêt, pour environ 60 000 € par an. Personne ne l'a demandé une fois le prix connu. Laissez les métiers proposer la durée, montrez-leur ce qu'elle coûte, puis faites trancher.

:::attention
Un objectif reste un vœu tant qu'aucun essai ne l'a confirmé. Notez à côté la durée constatée au dernier test, et sa date. Si le contrat d'un prestataire promet 48 heures, votre objectif de 16 heures n'existe pas.
:::

:::retenir
Le RPO dit combien de données on accepte de perdre, le RTO en combien de temps on veut reprendre. Le RTO reste sous la limite de l'activité, avec une marge. Définissez un niveau minimal et vérifiez les objectifs par un essai.
:::
