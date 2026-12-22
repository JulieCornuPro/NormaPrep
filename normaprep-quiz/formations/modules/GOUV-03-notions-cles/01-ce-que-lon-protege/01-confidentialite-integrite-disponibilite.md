---
ref: GOUV-03-01-01
titre: Confidentialité, intégrité, disponibilité
validation: lu
clauses: ["ISO 27000", "NIS2 art. 6"]
---

Trois incidents dans la PME de logistique, la même année. En mars, un commercial envoie par erreur la grille tarifaire d'un client à son concurrent. En juin, une faute de saisie change une adresse de livraison, et douze palettes partent dans la mauvaise ville. En octobre, l'application d'expédition tombe en panne toute une matinée.

Les trois concernent la sécurité de l'information, et le dernier n'a rien d'une attaque. Ils touchent chacun une qualité différente de l'information.

## Trois qualités à préserver

L'ISO/IEC 27000, qui fixe le vocabulaire des normes de cette famille, définit la sécurité de l'information comme la préservation de sa confidentialité, de son intégrité et de sa disponibilité. On les désigne souvent par leurs initiales : **CID**, ou *CIA* en anglais (*confidentiality, integrity, availability*).

| Critère | La question à poser | Quand il est atteint | Ce qui aide à le protéger |
|---|---|---|---|
| Confidentialité | Qui peut voir cette information ? | La grille tarifaire arrive chez un concurrent | Gestion des accès, chiffrement, vérification du destinataire |
| Intégrité | Peut-on se fier à cette information ? | L'adresse de livraison est fausse | Contrôle de saisie, double validation, journal des modifications |
| Disponibilité | L'aurons-nous au moment où il la faut ? | L'application est en panne | Sauvegardes, matériel de secours, maintenance |

![Les trois critères et leur incident dans la PME de logistique : un tarif envoyé au mauvais client pour la confidentialité, une adresse fausse pour l'intégrité, une application en panne pour la disponibilité](../images/triade-cid.png "Un incident pour chaque critère")

## L'intégrité, la plus discrète

Une panne se remarque en quelques minutes. Une fuite finit souvent par se savoir. Une donnée fausse peut circuler longtemps, car elle ressemble à une donnée juste. Dans l'exemple, personne n'a rien vu avant l'appel du client.

Les fraudes exploitent cette discrétion. Un courriel imite un fournisseur et annonce de nouvelles coordonnées bancaires ; le service comptable met la fiche à jour, et les paiements suivants partent chez le fraudeur. Un simple appel au numéro déjà connu du fournisseur suffit à l'éviter.

## D'autres critères, selon les besoins

Deux notions complètent parfois les trois premières.

- L'**authenticité** : l'information vient bien de celui qui prétend l'avoir envoyée. NIS2 la cite à côté des trois autres dans sa définition de la sécurité des réseaux et des systèmes d'information (article 6).
- La **traçabilité** : on peut retrouver qui a fait quoi, et quand. Les méthodes françaises l'ajoutent souvent, et l'on parle alors de critères **DICT**.

:::attention
La sécurité de l'information couvre aussi le papier et la parole. Un contrat oublié à l'imprimante ou une négociation racontée à voix haute dans le train sont des atteintes à la confidentialité.
:::

:::retenir
Confidentialité : seules les bonnes personnes voient l'information. Intégrité : on peut s'y fier. Disponibilité : elle est là quand on en a besoin. Une erreur ou une panne peut les atteindre autant qu'une attaque.
:::
