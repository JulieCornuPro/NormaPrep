---
ref: GOUV-09-01-02
titre: Plusieurs couches plutôt qu'un seul mur
validation: lu
clauses: ["ISO 27001 A.8.22", "NIS2 art. 21"]
---

« Nous avons un très bon pare-feu. » Un matin, un salarié ouvre une pièce jointe piégée. L'attaquant n'a pas franchi le mur : on lui a ouvert la porte de l'intérieur.

## La défense en profondeur

Aucune mesure n'est parfaite. On en place donc plusieurs, assez différentes pour ne pas échouer de la même façon. C'est la **défense en profondeur** (*defense in depth*).

![Animation : un courriel piégé passe le filtre, le salarié clique, l'antivirus ne reconnaît pas le programme, puis la segmentation du réseau arrête la progression. Les sauvegardes isolées restent intactes derrière](../images/plusieurs-couches.gif "Trois couches cèdent, la quatrième tient")

| Couche | Ce qu'elle fait | Si elle cède |
|---|---|---|
| Filtre de messagerie | Écarte la plupart des courriels piégés | Le salarié peut encore se méfier |
| Salarié formé | Ne clique pas, ou signale tout de suite | L'antivirus peut bloquer le programme |
| Antivirus du poste | Bloque les programmes connus | Le réseau est découpé en zones |
| Réseau segmenté | Empêche de passer du poste aux serveurs | Les sauvegardes sont hors d'atteinte |
| Sauvegardes isolées | Permettent de tout remettre en service | |

Cinq couches ne valent rien si elles reposent toutes sur le même point. Quand un seul compte d'administrateur commande le filtre, l'antivirus, le réseau et les sauvegardes, son vol les fait tomber ensemble. Cherchez ces points communs.

## Des fondations d'abord

Certaines mesures soutiennent toutes les autres : la gestion des accès, celle des changements, les sauvegardes, la surveillance du bon fonctionnement. Les auditeurs les appellent **contrôles généraux informatiques** (*IT general controls*, ITGC).

:::exemple Un contrôle bien fait sur un sol mou
L'application de paie exige deux validations avant tout virement. La règle est solide. Mais trois techniciens peuvent modifier la base de données directement, sans trace. La double validation ne protège que ceux qui passent par la porte.
:::

## Le Zero Trust

Pendant longtemps, on a fait confiance à ce qui se trouvait dans le réseau de l'entreprise. Avec le télétravail, le cloud et les prestataires, l'intérieur et l'extérieur se mélangent.

Le **Zero Trust**, que l'on peut traduire par « confiance zéro », propose de vérifier chaque accès : qui le demande, depuis quel appareil, pour quelle ressource. Être connecté au réseau de l'entreprise ne suffit plus.

Beaucoup de produits portent ce nom. Il s'agit pourtant d'une façon d'organiser les accès, qui se construit par étapes. La PME de logistique a commencé par le second facteur, puis par la suppression des comptes partagés. Prochaine étape : un prestataire de maintenance n'accédera plus qu'à la machine dont il s'occupe.

:::retenir
Combinez des mesures différentes, qui n'échouent pas pour la même raison, et cherchez le point commun qui les ferait tomber ensemble. Assurez les fondations : accès, changements, sauvegardes. Le Zero Trust vérifie chaque accès et se met en place progressivement.
:::
