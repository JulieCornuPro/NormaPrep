---
ref: GOUV-17-03-02
titre: Tester sans tout arrêter
validation: lu
clauses: ["ISO 22301 §8.5", "ISO 27001 A.5.30", "DORA art. 11"]
---

Le groupe électrogène d'une maison de retraite démarre chaque mois, à vide, pendant cinq minutes. Le technicien coche la case. Le soir de la tempête, il démarre, puis s'arrête au bout d'une demi-heure : le réservoir n'avait jamais été rempli.

## Du plus léger au plus réaliste

| Essai | Ce que l'on fait | Risque pour l'activité |
|---|---|---|
| Relecture | Vérifier contacts, versions, contrats | Aucun |
| Parcours du plan | Les responsables le lisent ensemble, étape par étape | Aucun |
| Simulation | Un scénario joué, comme dans GOUV-16 | Faible |
| Essai en parallèle | Le secours fonctionne à côté du système habituel | Faible à moyen |
| Bascule complète | On arrête le système habituel et l'on travaille sur le secours | Élevé |

Montez une marche quand la précédente est réussie. Beaucoup d'entreprises n'iront jamais jusqu'à la bascule complète, et c'est un choix acceptable s'il est écrit. Un essai en parallèle bien mené apprend déjà beaucoup.

## Tester une promesse

Un essai vérifie un objectif chiffré. « Les expéditions reprennent en 16 heures, avec quatre heures de données perdues au plus, au niveau de 25 camions. » À la fin, on compare.

| Point contrôlé | Prévu | Constaté |
|---|---|---|
| Durée de la reprise | 16 h | 15 h |
| Données perdues | 4 h | 3 h 40 |
| Camions planifiés | 25 | 27 |
| Personnes capables de le faire | Un remplaçant seul | Aide nécessaire à deux reprises |

L'essai est réussi, et la dernière ligne donne le travail du trimestre suivant.

Allez jusqu'au bout. Un serveur redémarré ne prouve pas qu'un camion peut partir. Demandez au chef de quai d'imprimer une vraie feuille de route.

## Penser à ce qui échappe

- Le remplaçant, seul, sans appeler le titulaire.
- Le fournisseur : répond-il la nuit ? Son contrat est-il encore valable ?
- Les lieux : la clé du second entrepôt, le nombre de prises, le parking.
- La durée : le secours tient-il trois jours, ou trois heures ?
- Le retour à la normale.

## Un programme léger

| Fréquence | Essai |
|---|---|
| Chaque mois | Restaurer un fichier pris au hasard |
| Chaque trimestre | Restaurer une application ; vérifier les contacts |
| Chaque année | Un exercice avec la direction ; une journée depuis le second entrepôt |
| Après un changement important | L'essai concerné |

La PME évite novembre et décembre. Chaque essai laisse un compte rendu daté, avec ses échecs. L'auditeur préfère un essai raté et corrigé à une année sans essai.

:::attention
Préparez l'essai comme un changement : une autorisation, une fenêtre, un retour arrière. Une bascule improvisée peut provoquer la panne qu'elle devait éviter.
:::

:::retenir
Progressez de la relecture à la bascule, selon votre besoin. Un essai compare un objectif chiffré à un résultat constaté, jusqu'au geste du métier. Faites agir le remplaçant, testez la durée et gardez le compte rendu.
:::
