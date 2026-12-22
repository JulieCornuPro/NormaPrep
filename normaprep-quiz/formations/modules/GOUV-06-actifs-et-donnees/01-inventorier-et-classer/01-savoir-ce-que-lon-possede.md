---
ref: GOUV-06-01-01
titre: Savoir ce que l'on possède
validation: lu
clauses: ["ISO 27001 A.5.9", "NIS2 art. 21", "DORA art. 8"]
---

Un éditeur annonce une faille grave dans un logiciel de planification de tournées. Le RSSI de la PME de logistique répond à la direction : « nous ne l'utilisons pas ». Deux jours plus tard, il apprend que l'équipe des tournées l'a acheté il y a un an, avec la carte bancaire du service. Toutes les adresses de livraison s'y trouvent.

On ne protège pas ce dont on ignore l'existence. L'**inventaire des actifs** sert à répondre vite à des questions simples : l'avons-nous, où est-ce, qui s'en occupe ?

## Deux familles à relier

GOUV-03 a défini l'actif : ce qui a de la valeur et que l'on veut protéger. Un inventaire utile distingue deux familles.

| Famille | Ce qu'elle contient | Dans la PME de logistique |
|---|---|---|
| Informations et activités | Ce qui a de la valeur pour l'entreprise | Le planning des expéditions, les grilles tarifaires, les contrats |
| Supports | Ce qui les stocke, les traite ou les transporte | L'application d'expédition, les serveurs, les tablettes, l'hébergeur, le local d'archives, les personnes qui détiennent un savoir unique |

L'intérêt vient du lien entre les deux. Si un serveur tombe en panne, on voit quelles activités s'arrêtent. Si une grille tarifaire fuite, on sait où elle se trouvait.

## Commencer par l'essentiel

Recenser tous les claviers de l'entreprise épuiserait l'équipe en trois semaines. La PME a procédé autrement.

1. Elle a demandé à chaque responsable d'activité ses cinq informations les plus importantes.
2. Pour chacune, elle a listé les applications, les équipements et les prestataires qui la portent.
3. Elle a complété avec les listes déjà existantes : achats, contrats de maintenance, comptes utilisateurs, outil de gestion du parc.

Au bout de deux semaines, elle disposait de vingt-deux informations et de trente et un supports. Le matériel courant, comme les écrans, est géré par lots.

## Ce qu'il faut noter

| Rubrique | Pourquoi |
|---|---|
| Identifiant et nom | Parler de la même chose |
| Propriétaire | Savoir qui décide |
| Dépositaire | Savoir qui agit |
| Classification | Savoir quelles règles appliquer |
| Emplacement, y compris l'hébergeur | Savoir où chercher, et quelles lois s'appliquent |
| Fin de support de l'éditeur | Prévoir le remplacement avant que les correctifs ne s'arrêtent |
| Date de la dernière vérification | Savoir si la ligne est encore fiable |

[Télécharger l'inventaire des actifs](../documents/inventaire-des-actifs.xlsx)

## Les outils que personne n'a déclarés

Le logiciel de tournées relève de l'**informatique fantôme** (*shadow IT*) : des outils utilisés sans que l'informatique le sache. On la repère dans les notes de frais, les relevés de carte bancaire et les accès au réseau.

Punir l'équipe la conduirait à mieux se cacher. Elle avait un besoin, et personne n'y avait répondu. La PME a gardé le logiciel, l'a rattaché au système de connexion de l'entreprise et a ajouté une règle : tout abonnement passe par une demande, avec une réponse sous cinq jours.

## Garder l'inventaire vivant

Un inventaire vieillit dès le lendemain. Reliez sa mise à jour à des moments qui existent déjà : la signature d'un achat, l'arrivée et le départ d'un salarié, la mise en service d'un projet. Ajoutez une vérification annuelle par chaque propriétaire.

La mesure A.5.9 de l'ISO 27001 demande un inventaire tenu à jour, avec des propriétaires. NIS2 cite la gestion des actifs parmi les mesures attendues (article 21). DORA demande aux entités financières d'identifier, de classer et de documenter leurs fonctions, leurs informations et leurs actifs informatiques, ainsi que les liens entre eux (article 8).

:::retenir
Partez des informations importantes, puis remontez vers les supports qui les portent. Notez pour chacun un propriétaire, un dépositaire, une classification et une date de vérification. Mettez l'inventaire à jour à chaque achat, arrivée, départ ou projet.
:::
