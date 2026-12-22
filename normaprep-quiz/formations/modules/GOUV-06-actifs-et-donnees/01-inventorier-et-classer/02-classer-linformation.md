---
ref: GOUV-06-01-02
titre: Classer l'information
validation: lu
clauses: ["ISO 27001 A.5.12", "ISO 27001 A.5.13"]
---

Un commercial doit envoyer une grille tarifaire à un client. Peut-il l'envoyer par courriel ? La mettre sur une clé USB ? La laisser sur son bureau à midi ? S'il doit lire quarante pages de politique pour le savoir, il fera comme d'habitude.

La **classification** lui donne la réponse en un mot, inscrit sur le document.

## Quatre niveaux

L'échelle reprend celle de la confidentialité, vue dans GOUV-03.

| Niveau | Si l'information fuite… | Exemples dans la PME de logistique |
|---|---|---|
| Public | Aucune gêne | Horaires, plaquette commerciale |
| Interne | Gêne interne | Planning des expéditions, notes de service |
| Confidentiel | Un client ou un partenaire est lésé | Grilles tarifaires, contrats |
| Très confidentiel | L'activité ou des personnes sont en danger | Projet de rachat, codes d'administration des serveurs |

![Quatre niveaux de classification, du public au très confidentiel, avec un exemple et la règle principale de chacun](../images/niveaux-de-classification.png "Un niveau, une règle simple")

Trois ou quatre niveaux suffisent. Avec six, deux personnes classeront le même document différemment.

:::attention
En France, « Secret » et « Très Secret » désignent des informations classifiées de défense nationale, protégées par la loi. « Diffusion restreinte » est aussi une mention de l'administration, avec ses propres règles. Évitez ces mots pour vos niveaux internes.
:::

## Une règle pour chaque geste

Un niveau sans consigne ne change rien. La PME a rempli ce tableau avec trois utilisateurs, puis l'a affiché près des imprimantes.

| Geste | Interne | Confidentiel | Très confidentiel |
|---|---|---|---|
| Envoyer hors de l'entreprise | Si le travail le demande | Par lien protégé, à une personne nommée | Accord du propriétaire, fichier chiffré |
| Imprimer | Oui | Oui, retrait immédiat | Seulement si le propriétaire l'autorise |
| Stocker | Espace partagé de l'entreprise | Dossier à accès limité | Dossier à liste nominative |
| Jeter | Corbeille ordinaire | Broyeur | Broyeur, avec un second témoin |

[Télécharger la fiche de classification](../documents/fiche-classification.docx)

## Qui classe, et comment on l'indique

Le propriétaire de l'information fixe le niveau. Celui qui crée un document applique le niveau prévu pour ce type d'information ; dans le doute, il choisit « Interne » et pose la question.

Le niveau se lit ensuite sur le document : en pied de page, dans le nom du dossier, ou par une étiquette que le logiciel de bureautique ajoute automatiquement. C'est l'objet de la mesure A.5.13 de l'ISO 27001, le marquage.

## Quand le niveau change

La plaquette d'un nouveau service est confidentielle jusqu'à son lancement, puis publique. Un contrat terminé depuis longtemps peut redevenir interne. Le propriétaire peut noter une date de révision dès le départ.

Classer trop haut a un coût. Si tout est confidentiel, les salariés cessent de regarder la mention, y compris le jour où elle compte.

:::a-faire Exemple vécu
Ajouter un cas réel (anonymisé) de document mal classé, trop haut ou trop bas, et ses conséquences.
:::

:::retenir
Trois ou quatre niveaux, fondés sur les conséquences d'une fuite, avec une consigne pour chaque geste courant. Le propriétaire fixe le niveau, le document le porte, et on le révise quand la situation change.
:::
