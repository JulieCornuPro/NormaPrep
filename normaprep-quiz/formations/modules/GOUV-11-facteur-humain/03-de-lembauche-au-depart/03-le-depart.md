---
ref: GOUV-11-03-03
titre: Le départ
validation: lu
clauses: ["ISO 27001 A.5.11", "ISO 27001 A.5.18", "ISO 27001 A.6.5"]
---

Un commercial quitte une agence de voyages un vendredi. Son ordinateur est rendu, son badge aussi. Le mois suivant, la responsable découvre qu'il consulte encore le fichier des clients : l'outil commercial est en ligne, et personne n'avait pensé à fermer ce compte. L'informatique ne savait même pas qu'il existait.

## Tout part d'une information

Les accès restent ouverts pour une raison banale : personne n'a prévenu. Les ressources humaines connaissent la date de départ. L'informatique ferme les comptes. Entre les deux, il faut un signal fiable.

| Quand | Qui | Quoi |
|---|---|---|
| Dès que la date est connue | Ressources humaines | Prévenir l'informatique et le responsable |
| La semaine précédente | Responsable | Organiser la transmission des dossiers, lister les outils en ligne utilisés |
| Le dernier jour | Informatique | Fermer les comptes à l'heure convenue, accès distants compris |
| Le dernier jour | Responsable | Récupérer ordinateur, téléphone, badge, clés, cartes |
| La semaine suivante | RSSI | Vérifier un échantillon : les comptes sont-ils vraiment fermés ? |

[Télécharger la fiche arrivée, changement, départ](../documents/arrivee-changement-depart.docx)

## Ce que l'on oublie

- **Les services en ligne** ouverts par une équipe, sans passer par l'informatique.
- **Les comptes partagés.** L'ancien collègue connaît toujours le mot de passe des réseaux sociaux. Il faut le changer.
- **Les accès techniques** : clés, jetons, comptes de test créés par un développeur.
- **Le téléphone personnel** où la messagerie professionnelle est installée.
- **Les prestataires.** Leur départ se décide ailleurs. Le contrat doit obliger leur employeur à vous prévenir.
- **Les choses attachées à une seule personne** : le nom de domaine enregistré à son adresse, la carte bancaire qui paie l'hébergement.

## Un départ difficile

Quand la relation est tendue, l'ordre des opérations compte. Les accès sensibles se ferment pendant l'entretien, et non le lendemain. L'informatique est prévenue par une seule personne, peu de temps avant. On reste courtois : la plupart des gens partent sans rien emporter, et ceux qui restent observent la manière dont on les traite.

Pour un administrateur informatique, prévoyez davantage. Il faut renouveler les mots de passe des comptes techniques qu'il connaissait, et vérifier qu'aucun accès parallèle n'existe.

## Le dernier entretien

Dix minutes suffisent pour rappeler que la confidentialité continue, et demander : « Y a-t-il un outil, un compte ou un fichier dont nous risquons de ne pas penser à nous occuper ? » La réponse contient souvent une surprise.

:::a-faire Exemple vécu
Ajouter un cas réel (anonymisé) de compte resté ouvert après un départ, et la façon dont il a été découvert.
:::

:::retenir
Les ressources humaines donnent le signal, le responsable récupère, l'informatique ferme, le RSSI vérifie un échantillon. Pensez aux services en ligne, aux mots de passe partagés et aux prestataires.
:::
