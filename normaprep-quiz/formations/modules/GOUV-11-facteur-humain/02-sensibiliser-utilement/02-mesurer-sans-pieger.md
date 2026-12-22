---
ref: GOUV-11-02-02
titre: Mesurer sans piéger
validation: lu
clauses: ["ISO 27001 §9.1", "ISO 27001 A.6.3"]
---

« Prime exceptionnelle de 500 €, cliquez ici pour la recevoir. » En plein gel des salaires, une entreprise envoie ce faux message à ses salariés. Beaucoup cliquent. Une page rouge leur apprend qu'ils ont échoué. Les syndicats protestent, la direction présente des excuses, et plus personne ne signale rien au service informatique pendant six mois.

Une **simulation d'hameçonnage** peut être utile. Tout dépend de ce qu'on en attend.

## Quel chiffre regarder ?

Le taux de clic est le plus connu. Il varie beaucoup avec la difficulté du message : un piège grossier donne 2 %, un piège très bien fait 30 %. Comparer deux campagnes différentes n'a alors guère de sens.

Deux autres chiffres décrivent mieux la capacité à réagir :

- la **part des personnes qui signalent** ;
- le **délai avant le premier signalement**.

![Comparaison de deux campagnes de même difficulté dans la PME : les clics passent de 18 à 11 %, les signalements de 5 à 40 %, le premier signalement arrive en 6 minutes au lieu de 3 heures](../images/deux-campagnes.png "180 salariés équipés d'une messagerie, deux messages de même difficulté")

En octobre, 20 personnes sur 180 ont encore cliqué. Ce nombre ne tombera jamais à zéro. En revanche, l'équipe aurait été prévenue en six minutes, à temps pour retirer le message des autres boîtes.

## Des règles pour simuler correctement

1. Annoncer que des simulations auront lieu dans l'année, sans donner les dates.
2. Informer les représentants du personnel et respecter le cadre applicable à ce type de suivi.
3. Écarter les sujets blessants : primes, licenciements, santé, famille.
4. Publier des résultats par service, sans jamais de nom. Prévoir des groupes assez grands pour que personne ne soit reconnaissable.
5. Expliquer tout de suite, en trois phrases, les indices qui permettaient de reconnaître le piège.
6. Remercier ceux qui ont signalé.

:::a-faire Vérification juridique
Confirmer le cadre français des simulations : information préalable des salariés, consultation du CSE, durée de conservation des résultats individuels.
:::

## Au-delà des simulations

| Ce que l'on veut savoir | Comment le mesurer |
|---|---|
| Les gens connaissent-ils le geste ? | Demander à dix personnes au hasard, chaque trimestre |
| L'appliquent-ils ? | Nombre de vrais messages signalés, demandes de vérification reçues |
| Le font-ils vite ? | Délai entre la perte d'un appareil et l'appel |
| Osent-ils parler ? | Part des incidents déclarés par la personne concernée |

Une hausse des signalements peut inquiéter un comité de direction. Expliquez-la : il n'y a pas forcément plus d'attaques, il y a davantage de gens qui parlent.

## Et ceux qui cliquent toujours ?

Regardez d'abord leur poste. Un recruteur ouvre cinquante pièces jointes d'inconnus par jour, parce que c'est son métier. Lui reprocher de cliquer serait absurde ; un outil qui ouvre les fichiers dans un espace isolé le protégera mieux qu'une quatrième formation.

La sanction garde une place, pour celui qui contourne volontairement une règle qu'il connaît. Elle suit la procédure disciplinaire de l'entreprise, avec les ressources humaines (mesure A.6.4 de l'ISO 27001).

:::retenir
Suivez les signalements et leur rapidité avant le taux de clic. Annoncez les simulations, évitez les sujets blessants et ne citez personne. Si un poste échoue souvent, changez ses outils.
:::
