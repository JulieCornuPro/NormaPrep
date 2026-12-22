---
ref: GOUV-15-03-02
titre: Chercher la cause, pas le coupable
validation: lu
clauses: ["ISO 27001 §10.2", "ISO 27001 A.5.27"]
---

Un serveur de l'entrepôt n'a reçu aucun correctif pendant cinq mois. Le technicien l'installe en une heure et classe l'affaire : « oubli ». Le mois suivant, un audit trouve un second serveur dans le même état.

## Corriger, puis empêcher le retour

La norme ISO 27001 distingue deux gestes que l'on confond souvent (clause 10.2).

| Geste | But | Ici |
|---|---|---|
| **Correction** | Supprimer le problème constaté | Installer les correctifs |
| **Action corrective** | Supprimer sa cause | Faire déclarer tout nouvel équipement avant sa mise en service |

GOUV-09 montre comment suivre l'action jusqu'à la preuve de clôture. Reste à trouver la bonne cause.

## Demander pourquoi, plusieurs fois

La méthode des **cinq pourquoi** (*five whys*) vient de l'industrie automobile. Chaque réponse devient la question suivante.

![Quatre pourquoi : le serveur n'était pas dans l'outil, il a été livré avec un convoyeur, la fiche de réception n'en parle pas, l'achat industriel se fait sans la DSI](../images/pourquoi.png "Du serveur oublié à la fiche de réception")

Ici, quatre questions ont suffi. Arrêtez-vous quand vous atteignez une chose que l'entreprise peut changer. « Les gens oublient » n'en est pas une.

Plusieurs causes se combinent souvent. Pour un incident grave, posez aussi la question d'à côté : pourquoi personne ne l'a-t-il vu pendant cinq mois ? Le rapport mensuel ne comptait que les serveurs connus de l'outil. Voilà une seconde action.

## Y en a-t-il d'autres ?

La norme demande de vérifier si le même problème existe ailleurs. La PME a cherché les équipements livrés avec des machines : elle en a trouvé quatre, dont deux sans correctifs. Cette recherche a pris une matinée. Elle a rapporté davantage que la correction elle-même.

## « Erreur humaine »

Ces deux mots ferment l'enquête trop tôt. Une personne a oublié une étape ; pourquoi l'oubli était-il possible, et pourquoi personne ne l'a-t-il rattrapé ? Une liste, un contrôle automatique ou une seconde personne auraient suffi.

Le reproche a un autre effet. L'équipe suivante cachera son erreur. GOUV-11 explique pourquoi l'on protège celui qui signale. La négligence volontaire ou la malveillance existent, et elles se traitent à part, avec les ressources humaines.

## L'action a-t-elle marché ?

Fermer une action quand le document est signé est tentant. Attendez de voir l'effet. Trois mois après la nouvelle fiche, la PME a reçu deux machines. Les deux serveurs étaient déclarés avant leur branchement. L'action est close ce jour-là.

[Télécharger la fiche d'action corrective](../documents/action-corrective.docx)

## Proportionner

Un mot de passe collé sur un écran ne mérite pas une enquête de deux jours. Réservez l'analyse complète aux problèmes graves et à ceux qui reviennent. Le même petit écart pour la troisième fois signale une cause commune.

:::retenir
La correction répare, l'action corrective empêche le retour. Demandez pourquoi jusqu'à une cause que l'entreprise peut changer, cherchez les cas semblables et ne clôturez qu'après avoir constaté l'effet. « Erreur humaine » est un début d'enquête.
:::
