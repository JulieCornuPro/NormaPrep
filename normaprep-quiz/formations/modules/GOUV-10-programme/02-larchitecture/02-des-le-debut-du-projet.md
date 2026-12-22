---
ref: GOUV-10-02-02
titre: La sécurité dès le début d'un projet
validation: lu
clauses: ["ISO 27001 A.5.8", "ISO 27001 A.8.25", "NIS2 art. 21"]
---

Le service commercial présente au RSSI un portail pour les clients. Il ouvre lundi. Le contrat est signé depuis quatre mois. Les mots de passe sont enregistrés en clair, et chaque client peut voir les commandes des autres en modifiant un chiffre dans l'adresse.

Le RSSI peut bloquer l'ouverture et passer pour un gêneur, ou laisser faire et accepter le risque à la place des autres. Aucune des deux issues n'est bonne. Il fallait se parler quatre mois plus tôt.

## Quatre rendez-vous

![Les quatre moments d'un projet, idée, choix du fournisseur, construction, mise en service, avec la question de sécurité à poser à chacun et l'effort de correction qui augmente](../images/quatre-rendez-vous.png "Plus on attend, plus corriger coûte cher")

| Moment | Ce que la sécurité apporte | Durée |
|---|---|---|
| Idée | Les besoins : quelles informations, quelle disponibilité, quelles obligations ? | 30 minutes |
| Choix du fournisseur | Les exigences à inscrire dans le contrat | Deux heures |
| Construction | Une relecture de la conception, puis des tests | Deux à cinq jours, selon le risque |
| Mise en service | La vérification que tout est prêt, et la liste des risques restants | Une demi-journée |

Le premier rendez-vous est le plus court et le plus utile. L'ISO 27001 demande d'intégrer la sécurité à la gestion de projet, quel que soit le projet (mesure A.5.8). Un déménagement ou un nouveau camion connecté sont donc concernés, autant qu'un logiciel.

[Télécharger la fiche sécurité d'un projet](../documents/securite-dun-projet.docx)

## Doser l'effort

Tous les projets ne demandent pas quatre rendez-vous. Six questions rapides permettent de trier.

1. Le projet traite-t-il des informations confidentielles ?
2. Est-il accessible depuis Internet ?
3. Une activité essentielle en dépendra-t-elle ?
4. Un nouveau fournisseur accédera-t-il à nos systèmes ?
5. Une loi ou un contrat impose-t-il quelque chose ?
6. Pourrait-il mettre des personnes en danger ?

Aucun oui : une fiche suffit, et le projet avance. Un oui ou deux : les quatre rendez-vous, en version courte. Trois ou plus : un accompagnement complet, avec une analyse de risques.

## Une décision que l'on peut retrouver

Pourquoi avoir choisi cet hébergeur ? Deux ans plus tard, plus personne ne sait. Pour les choix importants, dix lignes suffisent : le contexte, les options, la décision, ses raisons, et ce qui obligerait à la revoir. Les architectes appellent cela un **compte rendu de décision** (*architecture decision record*, ADR).

## Qui dit oui ?

Le RSSI et l'architecte donnent un avis. La personne responsable de l'activité décide d'ouvrir, et accepte les risques restants dans la limite de ses pouvoirs.

:::exemple Le portail, version suivante
La directrice commerciale reporte l'ouverture de trois semaines. Le fournisseur corrige les mots de passe et le cloisonnement entre clients. Il reste un défaut mineur : la session ne se ferme pas toute seule. Elle accepte ce risque pour deux mois, par écrit. Son projet suivant commence par un appel au RSSI.
:::

:::retenir
Posez les questions de sécurité quand le projet n'est encore qu'une idée, puis au choix du fournisseur, pendant la construction et avant l'ouverture. Adaptez l'effort au risque. Le responsable de l'activité décide, et la décision s'écrit.
:::
