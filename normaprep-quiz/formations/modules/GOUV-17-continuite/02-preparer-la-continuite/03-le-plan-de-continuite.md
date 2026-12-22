---
ref: GOUV-17-02-03
titre: Le plan de continuité
validation: lu
clauses: ["ISO 22301 §8.4", "ISO 27001 A.5.29", "NIS2 art. 21", "DORA art. 11"]
---

« Nous avons un plan de reprise. » Le document décrit en détail l'ordre de démarrage des serveurs. Il ne dit pas où s'installent les gens, qui prévient les clients, ni comment on paie les intérimaires. L'informatique redémarrera dans une entreprise vide.

## PCA et PRA

![Le plan de continuité d'activité englobe les personnes, les lieux, les fournisseurs et les messages, ainsi que le plan de reprise informatique](../images/pca-et-pra.png "L'un contient l'autre")

- Le **plan de continuité d'activité** (PCA, *business continuity plan*) organise toute l'entreprise pour continuer, même au ralenti.
- Le **plan de reprise d'activité** (PRA, *disaster recovery plan*) remet l'informatique en route. Il fait partie du premier.

Le vocabulaire varie en France : certains appellent PRA la reprise de toute l'activité. Demandez toujours ce que couvre le document.

Le **plan de réponse** de GOUV-16 traite la cause, l'attaque. Le plan de continuité traite l'effet, l'arrêt. Lors d'une cyberattaque, les deux fonctionnent ensemble.

## Une fiche par activité

La PME a quatre fiches d'une page, dans l'ordre de l'analyse d'impact.

| Rubrique | Fiche « Expéditions » |
|---|---|
| Déclenchement | Planification indisponible depuis une heure, ou site inaccessible |
| Dans la première heure | Sortir les feuilles imprimées, appeler les chefs de quai |
| Niveau minimal | 25 camions sur 40, produits frais d'abord |
| Où, avec qui | Second entrepôt, douze places ; huit personnes nommées par fonction |
| Durée supportable | Deux jours, puis renfort de quatre personnes |
| Retour à la normale | Saisir les tournées faites à la main, vérifier les stocks, faire signer le chef de quai |

La dernière ligne est la plus souvent absente. Revenir crée une seconde période fragile : deux jours de données sur papier à ressaisir, sans erreur.

## Qui déclenche ?

Le plan nomme la personne qui le met en route, son remplaçant, et les critères. Chez la PME, le directeur des opérations peut le faire seul, à toute heure. Un critère mesurable, « une heure d'arrêt », évite d'attendre « encore dix minutes » jusqu'au soir.

Déclencher pour rien coûte une demi-journée. Déclencher trop tard coûte des clients.

## L'ordre de redémarrage

L'informatique ne repart pas dans l'ordre des envies. Le réseau et l'annuaire d'abord, puis la planification, puis le reste. La DSI établit cet ordre à partir des priorités approuvées par la direction. L'exemple de GOUV-15 a montré ce que l'on perd quand les clés de licence manquent au moment de redémarrer.

[Télécharger le modèle de plan de continuité](../documents/plan-de-continuite.docx)

## Le garder vivant

Un déménagement, un nouveau logiciel, un départ : chacun peut rendre le plan faux. Ajoutez une question à la gestion des changements de GOUV-10 : « Est-ce que cela modifie une fiche de continuité ? » Une révision complète a lieu chaque année, avec l'analyse d'impact.

Comme le plan de réponse, il existe sur papier, hors des locaux.

:::retenir
Le plan de continuité couvre toute l'activité, la reprise informatique en fait partie. Une fiche par activité indique le déclenchement, le niveau minimal, les moyens, la durée supportable et le retour à la normale. Le déclencheur et son remplaçant sont nommés.
:::
