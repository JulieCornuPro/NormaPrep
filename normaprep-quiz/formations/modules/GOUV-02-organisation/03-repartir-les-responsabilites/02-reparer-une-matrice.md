---
ref: GOUV-02-03-02
titre: "S'exercer : réparer une matrice RACI"
validation: lu
---

Un distributeur de matériel médical vous montre la matrice préparée par son service informatique. Chaque ligne a un défaut. Cherchez-les avant de lire la suite.

| Activité | Direction | RSSI | DSI | Métier | Ressources humaines |
|---|---|---|---|---|---|
| 1. Corriger les failles critiques | I | A | A/R | I | |
| 2. Retirer les accès au départ d'un salarié | | C | R | | I |
| 3. Accepter un risque sur l'application de commande | I | A | C | C | |
| 4. Analyser les risques d'un nouveau fournisseur | C | R | C | C | C |
| 5. Sensibiliser les salariés | I | A/R | I | I | I |

## Les réponses

**Ligne 1 : deux A.** Si une faille n'est pas corrigée, le RSSI et le DSI pourront chacun montrer l'autre. La DSI corrige, elle rend donc des comptes. Le RSSI fixe le délai et suit l'indicateur : il passe en C.

**Ligne 2 : aucun A.** Les ressources humaines connaissent la date de départ avant tout le monde, et elles sont seulement informées. Une répartition possible : les ressources humaines rendent des comptes sur le processus de départ (A) et transmettent la date, la DSI retire les accès (R).

**Ligne 3 : le A est au mauvais endroit.** Accepter un risque sur la commande revient au métier, qui en subira les conséquences, ou à la direction si le risque est élevé. Le RSSI analyse et conseille : il passe en C.

**Ligne 4 : quatre C et aucun A.** Tout le monde donne son avis, personne ne conclut. Le service qui veut ce fournisseur prend le A. On garde comme C ceux dont l'avis peut changer la décision.

**Ligne 5 : correcte sur la forme, faible sur le fond.** Le RSSI réalise et répond de tout, et les managers sont seulement informés. La sensibilisation fonctionne mieux quand ils y participent : un R pour le métier et pour les ressources humaines, qui organisent les sessions avec le RSSI.

## La matrice réparée

| Activité | Direction | RSSI | DSI | Métier | Ressources humaines |
|---|---|---|---|---|---|
| 1. Corriger les failles critiques | I | C | A/R | I | |
| 2. Retirer les accès au départ d'un salarié | | C | R | I | A |
| 3. Accepter un risque sur l'application de commande | I | C | C | A/R | |
| 4. Analyser les risques d'un nouveau fournisseur | I | R | C | A | |
| 5. Sensibiliser les salariés | I | A/R | I | R | R |

D'autres réponses se défendent. Dans une entreprise où la DSI gère elle-même les départs, elle peut porter le A de la ligne 2. Vérifiez alors qu'elle reçoit la date de départ à temps.

:::attention
Une personne qui porte le A sur la moitié des lignes est un signal. Elle n'aura pas le temps de répondre de tout, et son absence bloquera plusieurs activités à la fois.
:::

:::retenir
Relisez une matrice ligne par ligne : y a-t-il un seul A, est-il porté par celui qui subit les conséquences ou qui maîtrise le résultat, et chaque C peut-il vraiment changer la décision ?
:::
