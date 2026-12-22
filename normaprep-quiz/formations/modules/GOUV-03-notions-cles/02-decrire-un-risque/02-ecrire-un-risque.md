---
ref: GOUV-03-02-02
titre: Écrire un risque que tout le monde comprend
validation: lu
clauses: ["ISO 27001 §6.1.2", "EBIOS RM (ANSSI)"]
---

Un registre des risques contient la ligne « Cyber : élevé ». Le comité de direction demande ce qu'il faut faire. Personne ne peut répondre, car la ligne ne dit ni ce qui pourrait arriver, ni à quoi, ni avec quel effet.

## Une phrase, quatre éléments

Un risque bien écrit tient en une phrase :

> **[Une menace]** exploite **[une vulnérabilité]** sur **[un actif]**, ce qui entraîne **[une conséquence pour l'activité]**.

| Trop vague | Exploitable |
|---|---|
| Cyberattaque | Un groupe criminel entre par l'accès à distance sans second facteur et chiffre l'application d'expédition, ce qui arrête les livraisons pendant quatre jours |
| Erreur humaine | Un salarié envoie une grille tarifaire au mauvais destinataire, faute de vérification avant l'envoi, ce qui révèle nos prix à un concurrent |
| Problème fournisseur | L'éditeur de l'application d'expédition cesse son activité alors que nous n'avons ni copie des données ni solution de remplacement, ce qui bloque les commandes |

Avec la colonne de droite, les réponses possibles se lisent dans la phrase. Sur la première ligne, on peut ajouter le second facteur, qui supprime la faiblesse, ou accélérer le redémarrage, qui réduit la durée de l'arrêt.

## Les erreurs fréquentes

**Écrire une mesure absente.** « Pas d'antivirus » est un constat. Demandez « et alors, que pourrait-il se passer ? » jusqu'à atteindre une conséquence pour l'activité.

**S'arrêter à la technique.** « Le serveur SRV-12 est chiffré » ne parle qu'à l'informatique. « Les expéditions s'arrêtent » parle à la direction.

**Tout mettre dans une ligne.** « Incendie, panne ou vol dans l'entrepôt » mélange trois scénarios, qui n'ont ni la même vraisemblance ni les mêmes réponses.

**Décrire un événement déjà survenu.** S'il a eu lieu, c'est un **incident**, et il se traite comme tel. Le risque qu'il se reproduise peut, lui, entrer au registre.

## D'un vocabulaire à l'autre

Les mots changent selon les méthodes. EBIOS Risk Manager, la méthode de l'ANSSI (l'agence nationale de la sécurité des systèmes d'information), emploie les siens.

| Ce module | EBIOS Risk Manager | En anglais |
|---|---|---|
| Activité ou information essentielle | Valeur métier | *Primary asset* |
| Ressource qui la porte | Bien support | *Supporting asset* |
| Auteur ou origine de la menace | Source de risque | *Risk source* |
| Conséquence crainte | Événement redouté | *Feared event* |

Choisissez un vocabulaire et gardez-le dans tous vos documents. Le lexique ci-dessous réunit les termes de ce module, avec leur équivalent anglais et un exemple pour chacun.

[Télécharger le lexique du risque](../documents/lexique-du-risque.docx)

:::retenir
Un risque s'écrit en une phrase : une menace, une vulnérabilité, un actif, une conséquence pour l'activité. Si la phrase ne suggère aucune action possible, elle est encore trop vague.
:::
