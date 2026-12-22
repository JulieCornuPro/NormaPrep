---
ref: GOUV-10-03-03
titre: Une configuration de référence
validation: lu
clauses: ["ISO 27001 A.8.9"]
---

Quarante tablettes, livrées le même jour, installées par trois techniciens. Un an plus tard, douze n'ont pas de code, sept acceptent n'importe quelle application et une affiche encore le mot de passe d'usine. Chacun avait suivi sa propre méthode.

## Définir le bon réglage une seule fois

Une **configuration de référence** (*baseline*) décrit les réglages approuvés pour un type d'équipement. On l'applique à l'identique, puis on compare.

| Pour les tablettes des conducteurs | Réglage de référence |
|---|---|
| Verrouillage | Code à six chiffres, blocage après dix essais |
| Applications | Liste approuvée uniquement |
| Stockage | Chiffré |
| Mises à jour | Automatiques, la nuit |
| En cas de perte | Effacement à distance activé |

L'éditeur et l'ANSSI publient des recommandations pour beaucoup de systèmes. Partez-en, puis adaptez. Retirez ce qui vous gêne sans protéger, et notez pourquoi.

Une référence par famille suffit : postes, serveurs, tablettes, équipements réseau, services en ligne. Pour ces derniers, les réglages par défaut favorisent souvent la facilité ; un partage ouvert à « toute personne disposant du lien » en est un exemple courant.

## La dérive

Avec le temps, les équipements s'écartent de la référence. Un réglage est changé pour un dépannage, puis oublié. C'est la **dérive de configuration** (*configuration drift*).

La PME compare chaque mois les équipements à leur référence. En mars, l'outil signale quatre écarts :

- deux tablettes sans code, après une réparation : à remettre en conformité ;
- un serveur avec un port ouvert, prévu par un changement approuvé : la référence est à compléter ;
- un compte d'administration inconnu : à traiter comme un incident possible, jusqu'à preuve du contraire.

Chaque écart a donc trois explications possibles : une erreur, une référence dépassée, ou une intrusion.

## Qui modifie la référence ?

Modifier une référence change des dizaines d'équipements d'un coup. Elle suit donc le circuit des changements, avec un numéro de version. On conserve l'ancienne, au cas où il faudrait y revenir.

Les grandes organisations relient tout cela dans une base de gestion des configurations (*configuration management database*, CMDB). Un inventaire tenu à jour et un dossier de références versionnées rendent déjà le même service à une petite équipe.

:::a-faire Exemple vécu
Ajouter un cas réel (anonymisé) de changement mal préparé ou de réglage oublié, et ce qu'il a coûté.
:::

:::retenir
Écrivez un réglage de référence par famille d'équipements, appliquez-le partout et comparez régulièrement. Un écart signale une erreur, une référence à mettre à jour ou une intrusion : cherchez laquelle.
:::
