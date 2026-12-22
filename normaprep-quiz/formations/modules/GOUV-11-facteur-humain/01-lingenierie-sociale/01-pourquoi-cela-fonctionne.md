---
ref: GOUV-11-01-01
titre: Pourquoi cela fonctionne
validation: lu
clauses: ["ISO 27001 §7.3"]
---

Vendredi, 17 h 40. Une assistante de la PME de logistique reçoit un appel. « Bonjour, c'est Thomas, du support informatique. Votre compte envoie des messages bizarres, je dois le bloquer avant le week-end. Sauf si on règle ça ensemble, vous allez recevoir un code. » L'assistante veut rentrer chez elle, craint d'avoir fait une bêtise et trouve Thomas plutôt aimable. Elle lit le code à voix haute.

Thomas n'existe pas. Il avait déjà le mot de passe, il lui manquait ce code.

## Une définition simple

L'**ingénierie sociale** (*social engineering*) consiste à obtenir d'une personne ce que la technique refuse de donner : un accès, une information, un virement, une porte ouverte.

L'assistante connaissait la règle. Elle l'avait même lue le mois précédent. Une bonne attaque choisit un moment où la règle ne vient pas à l'esprit.

## Les leviers

| Levier | Ce que la personne se dit | Exemple |
|---|---|---|
| Autorité | « Je ne vais pas contredire le directeur » | Un message signé du dirigeant |
| Urgence | « Pas le temps de vérifier » | « Avant 18 heures, sinon le camion ne part pas » |
| Peur | « J'ai fait une erreur » | « Votre compte sera fermé » |
| Envie d'aider | « Il a l'air perdu, le pauvre » | Un livreur les bras chargés devant la porte |
| Curiosité | « Tiens, les salaires ? » | Un fichier « Augmentations » reçu par erreur |
| Habitude | « Comme d'habitude » | Une facture semblable aux dix précédentes |

Ces réflexes sont des qualités au travail. Une entreprise où personne n'aide personne fonctionnerait mal. On ne cherche donc pas à les supprimer.

![Un faux message annoté : l'expéditeur imite le transporteur, l'objet crée l'urgence, le texte fait peur, le bouton mène à une autre adresse](../images/anatomie-dun-message.png "Quatre éléments à regarder, dans un message inventé")

## Les fautes d'orthographe ne suffisent plus

Pendant longtemps, on repérait un faux message à son français approximatif. Les outils d'intelligence artificielle écrivent maintenant sans faute, dans le ton de l'entreprise. Ils imitent aussi une voix à partir d'un court enregistrement.

Regardez plutôt la **demande**. Un message qui réclame un code, un paiement, un secret ou une exception mérite une vérification, même s'il est parfaitement rédigé.

:::attention
« L'humain est le maillon faible » est une phrase courante, et peu utile. Elle désigne un coupable avant toute analyse. Si une seule erreur suffit à arrêter l'entreprise, il manque une protection derrière la personne.
:::

:::retenir
L'ingénierie sociale exploite des réflexes utiles : obéir, aider, aller vite. L'apparence d'un message ne prouve plus rien. Ce qu'il demande est un meilleur signal.
:::
