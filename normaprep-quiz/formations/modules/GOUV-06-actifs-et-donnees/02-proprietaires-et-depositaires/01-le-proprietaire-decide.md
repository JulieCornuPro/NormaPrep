---
ref: GOUV-06-02-01
titre: Le propriétaire décide, le dépositaire exécute
validation: lu
clauses: ["ISO 27001 A.5.9", "ISO 27001 A.5.10"]
---

« Les données sont sur nos serveurs, donc c'est l'informatique qui en est responsable. » Ce raisonnement met l'informatique dans une position impossible : décider qui peut voir les grilles tarifaires, sans connaître ni les clients ni les enjeux commerciaux.

## Trois rôles

| Rôle | Ce qu'il fait | Pour les grilles tarifaires |
|---|---|---|
| **Propriétaire** (*owner*) | Décide du niveau de classification, des accès, de la durée de conservation. Répond de la protection | Le directeur commercial |
| **Dépositaire** (*custodian*) | Applique ces décisions : droits, sauvegardes, correctifs, suppression. Signale les difficultés | La DSI, et l'hébergeur |
| **Utilisateur** (*user*) | Se sert de l'information pour son travail, selon les règles. Signale les anomalies | Les commerciaux |

Le mot « propriétaire » ne désigne pas la propriété juridique, qui reste à l'entreprise ou à son client. Il désigne la personne qui a l'autorité pour décider.

En reprenant la matrice RACI de GOUV-02, le propriétaire porte le A et le dépositaire un R.

## Choisir le bon propriétaire

Cherchez la personne qui subirait les conséquences d'une fuite, d'une erreur ou d'une panne, et qui a le pouvoir de décider. C'est presque toujours un responsable d'activité.

| Actif | Mauvais choix | Meilleur choix |
|---|---|---|
| Fichier de paie | L'informatique, parce qu'elle gère le serveur | Le responsable des ressources humaines |
| Application d'expédition | Le prestataire qui la maintient | Le directeur des opérations |
| Site web | L'agence qui l'a construit | Le responsable de la communication |
| Messagerie, réseau | « Tout le monde » | Le DSI : ce sont des outils communs, dont il fixe les règles |

La dernière ligne montre que la DSI peut être propriétaire, pour les services techniques partagés.

## Quand le dépositaire n'est pas d'accord

Le directeur commercial demande que tous les commerciaux puissent exporter la totalité des tarifs. La DSI voit le risque : un salarié qui part chez un concurrent emporterait tout. Elle ne peut pas refuser à sa place, mais elle ne doit pas exécuter sans rien dire.

Elle écrit ce qu'elle craint et propose autre chose : un export limité aux clients de chaque commercial. Si le directeur maintient sa demande, il accepte un risque, et la décision suit le circuit prévu, avec l'avis du RSSI.

:::exemple Un propriétaire qui joue son rôle
Une fois par trimestre, le directeur commercial reçoit la liste des vingt-six personnes qui accèdent aux tarifs. En avril, il en retire quatre : deux ont changé de service, une est partie, et il ne connaît pas la dernière. La DSI identifie un ancien compte de test et le supprime.
:::

## Si le poste est vacant

Un actif dont le propriétaire a quitté l'entreprise n'a plus personne pour décider. La responsabilité remonte alors au supérieur hiérarchique, jusqu'à une nouvelle désignation. L'inventaire attribue donc chaque actif à une fonction, et la liste de départ des salariés comporte une ligne pour transférer ces rôles.

:::retenir
Le propriétaire décide et répond de la protection ; le dépositaire applique et alerte ; l'utilisateur respecte les règles. Le propriétaire est celui qui subit les conséquences et peut trancher, rarement celui qui gère le serveur.
:::
