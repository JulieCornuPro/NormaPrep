---
ref: GOUV-06-03-03
titre: Détruire pour de bon
validation: lu
clauses: ["ISO 27001 A.7.14", "ISO 27001 A.8.10"]
---

Mettre un fichier à la corbeille, puis la vider, retire son nom d'une liste. Le contenu reste sur le disque jusqu'à ce que d'autres données le recouvrent, et des logiciels gratuits savent le retrouver. Il en va souvent de même après un formatage rapide.

Ces traces s'appellent la **rémanence** des données (*data remanence*).

## La méthode dépend du support

| Méthode | Principe | Convient à | Limite |
|---|---|---|---|
| Réécriture | On écrit d'autres données par-dessus | Disques durs magnétiques en bon état | Peu fiable sur les SSD et les clés USB, qui déplacent les données en interne |
| Démagnétisation | Un champ magnétique puissant efface le support | Disques durs magnétiques et bandes | Sans effet sur les SSD et les CD |
| Effacement cryptographique | On détruit la clé d'un support chiffré, ce qui rend son contenu illisible | SSD, téléphones, cloud | Le support devait être chiffré dès le départ, et aucune copie de la clé ne doit subsister |
| Destruction physique | Broyage, incinération | Tous les supports | Le matériel est perdu |

![Quelle méthode pour quel support : disque dur, SSD ou téléphone, papier, cloud](../images/detruire-selon-le-support.png "Choisir selon le support")

Le guide NIST SP 800-88, de l'institut américain des normes et de la technologie, sert souvent de référence ; sa deuxième révision date de septembre 2025. Il distingue trois niveaux d'exigence : effacer (*clear*), purger (*purge*) et détruire (*destroy*). Plus l'information est sensible, plus le niveau choisi monte, surtout si le support quitte l'entreprise. Pour l'effacement cryptographique, il pose des conditions précises sur le chiffrement et la gestion des clés : demandez à l'informatique de les vérifier avant de s'y fier.

:::attention
La solution la plus simple se prépare à l'achat : chiffrez tous les disques dès le premier jour. Le moment venu, il suffit de détruire la clé, et un portable volé pose beaucoup moins de problèmes.
:::

## Les endroits que l'on oublie

- Le disque dur du photocopieur, qui peut garder des copies des documents numérisés. Le contrat de location doit prévoir son effacement.
- Les sauvegardes : une donnée supprimée aujourd'hui y reste jusqu'à leur remplacement. Notez ce délai.
- Les téléphones et tablettes rendus au fournisseur.
- Les cartons d'archives, pendant un déménagement.

## Dans le cloud

Vous ne pouvez pas broyer le disque d'un hébergeur. Le contrat doit donc prévoir comment vous récupérez vos données à la fin, sous quel délai le fournisseur supprime ce qui reste, sauvegardes comprises, et quelle attestation il remet. Ces clauses se négocient avant la signature.

## Garder la preuve

Une destruction sans trace se discute. Un **procès-verbal** indique ce qui a été détruit, avec le numéro de série, la méthode, la date et les personnes présentes. Si un prestataire s'en charge, rapprochez son certificat de votre inventaire : dix-neuf numéros pour vingt disques confiés, c'est un disque à retrouver.

[Télécharger le procès-verbal de destruction](../documents/proces-verbal-destruction.docx)

:::retenir
Supprimer un fichier ne l'efface pas. Choisissez la méthode selon le support et la sensibilité, pensez aux sauvegardes et aux photocopieurs, et gardez une preuve à rapprocher de l'inventaire.
:::
