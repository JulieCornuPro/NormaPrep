---
ref: GOUV-06-02-02
titre: Accorder les accès, puis les revoir
validation: lu
clauses: ["ISO 27001 A.5.15", "ISO 27001 A.5.18", "NIS2 art. 21"]
---

Une assistante a commencé à l'accueil, puis elle est passée à la comptabilité, avant de rejoindre les achats. À chaque étape, on lui a ouvert de nouveaux accès. Personne n'a fermé les anciens. Elle peut aujourd'hui créer un fournisseur, saisir sa facture et la faire payer.

Elle n'en a sans doute pas conscience. Celui qui volerait son mot de passe, lui, le découvrirait vite.

## Deux principes pour accorder

- Le **besoin d'en connaître** (*need to know*) : on ouvre une information à ceux qui en ont besoin pour leur travail. Être directeur ne suffit pas pour lire les dossiers médicaux des salariés.
- Le **moindre privilège** (*least privilege*) : parmi les droits possibles, on donne le plus faible qui permette de travailler. Celui qui consulte un tarif n'a pas à pouvoir le modifier.

## Le circuit d'une demande

![Animation : une commerciale demande un accès, le directeur commercial propriétaire décide, la DSI dépositaire ouvre le droit, puis le propriétaire revoit la liste chaque trimestre](../images/circuit-dun-acces.gif "Demander, décider, ouvrir, revoir")

1. L'utilisateur ou son responsable demande l'accès, avec le motif et la durée.
2. Le propriétaire accepte, réduit ou refuse.
3. Le dépositaire ouvre le droit accordé et l'enregistre.
4. Le propriétaire revoit la liste à intervalle régulier.

Pour éviter une demande par dossier, on regroupe les droits par fonction. Un nouveau commercial reçoit d'un coup le **profil** « commercial », que le propriétaire a approuvé une fois. Les demandes individuelles deviennent des exceptions, avec une date de fin.

## Les moments à ne pas manquer

| Moment | Ce qu'il faut faire |
|---|---|
| Arrivée | Donner le profil de la fonction, rien de plus |
| Changement de poste | Retirer les anciens droits, puis donner les nouveaux |
| Départ | Fermer tous les accès le dernier jour, récupérer le matériel |
| Fin d'une mission de prestataire | Fermer les accès à la date prévue au contrat |

Le changement de poste est le plus souvent oublié. Le salarié est toujours là, et rien ne semble urgent.

## Une revue qui sert à quelque chose

Un responsable reçoit un fichier de 400 lignes avec la question « validez-vous ces accès ? ». Il répond oui, sans lire. Pour obtenir une vraie réponse, présentez-lui une liste courte et des questions précises.

| Au lieu de | Demandez |
|---|---|
| « Validez-vous ces 400 lignes ? » | « Voici les neuf personnes qui peuvent modifier les tarifs. Lesquelles en ont encore besoin ? » |
| « Tout est correct ? » | « Ces trois comptes n'ont pas servi depuis six mois. Peut-on les fermer ? » |

La fréquence suit la sensibilité : chaque trimestre pour les droits d'administration et les informations très confidentielles, une fois par an pour le reste. Gardez la liste datée et la réponse : la mesure A.5.18 de l'ISO 27001 demande que les droits soient attribués, revus, modifiés et supprimés selon les règles, et un auditeur demandera à le voir.

:::attention
Les comptes partagés échappent à la revue, car on ne sait pas qui les utilise. Remplacez-les par des comptes individuels, en commençant par ceux qui peuvent modifier ou supprimer.
:::

:::retenir
Le propriétaire accorde le minimum nécessaire, le dépositaire ouvre les droits, et la liste est revue régulièrement avec des questions précises. Surveillez surtout les changements de poste.
:::
