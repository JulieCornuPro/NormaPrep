---
ref: GOUV-06-03-01
titre: La vie d'une information
validation: lu
clauses: ["ISO 27001 A.5.14", "ISO 27001 A.7.10", "ISO 27001 A.8.11"]
---

La grille tarifaire d'un client naît dans un tableur en janvier. Elle est enregistrée, envoyée, consultée, remplacée l'année suivante, puis archivée. À chaque étape, elle court un risque différent. Une protection solide sur le serveur ne sert plus à rien quand la grille part en pièce jointe.

## Six étapes

![Animation : les six étapes de la vie d'une grille tarifaire, création, stockage, utilisation, transfert, archivage, destruction, avec la précaution principale à chacune](../images/cycle-de-vie.gif "La vie d'une grille tarifaire")

| Étape | Ce qui peut mal tourner | Ce qui protège |
|---|---|---|
| Création | Le document n'a ni niveau ni propriétaire | Un modèle qui porte déjà la mention « Confidentiel » |
| Stockage | Un serveur ou un portable est volé, un accès est trop large | Chiffrement, accès limités, sauvegarde |
| Utilisation | Une copie est enregistrée sur un poste personnel, un écran est visible dans le train | Droits réduits, filtre d'écran, sensibilisation |
| Transfert | Mauvais destinataire, message intercepté | Lien protégé avec une date d'expiration, vérification de l'adresse |
| Archivage | On oublie que l'archive existe, avec ses accès d'origine | Un espace distinct, des accès réduits, une date de fin |
| Destruction | Le fichier est supprimé, ses copies restent | Une méthode adaptée au support, et une preuve |

## Au repos, en mouvement, en cours d'utilisation

Les équipes techniques regroupent souvent ces étapes en trois états.

- **Au repos** (*at rest*) : l'information est stockée. On chiffre le disque ou la base.
- **En transit** (*in transit*) : elle circule. On chiffre la communication, comme le fait le cadenas du navigateur.
- **En cours d'utilisation** (*in use*) : elle est affichée ou traitée. Elle est alors lisible, et ce sont surtout les droits d'accès et le comportement des personnes qui la protègent.

Quand un fournisseur affirme que « tout est chiffré », demandez-lui dans lequel de ces états, et qui détient les clés.

## Les copies

Une information existe rarement en un seul exemplaire. La grille tarifaire se trouve sur le serveur, dans la boîte d'envoi du commercial, dans celle du client, sur trois sauvegardes et parfois sur une clé USB.

Avant de créer une copie, posez-vous une question : un lien vers l'original suffirait-il ? Il évite les versions périmées et permet de couper l'accès plus tard.

## Montrer moins, protéger mieux

Il arrive que l'on ait besoin d'un fichier sans avoir besoin de tout son contenu. Un prestataire qui teste une application peut travailler avec de faux clients. Un conseiller au téléphone peut se contenter des quatre derniers chiffres d'un compte bancaire. Remplacer ou cacher les valeurs sensibles s'appelle le **masquage** (*data masking*), prévu par la mesure A.8.11 de l'ISO 27001.

:::retenir
Une information traverse six étapes, et chacune demande sa propre protection. Limitez les copies, préférez un lien à une pièce jointe, et ne montrez que ce qui est utile.
:::
