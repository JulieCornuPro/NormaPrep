---
ref: GOUV-16-01-02
titre: Un plan de réponse qui tient en huit pages
validation: lu
clauses: ["ISO 27001 A.5.24", "ISO 27001 A.5.26", "NIS2 art. 21"]
---

Une entreprise de menuiserie avait un excellent plan de réponse, rédigé par un cabinet. Il comptait 74 pages. Le matin de l'attaque, il était sur le serveur chiffré.

## Ce que contient le plan

Le **plan de réponse aux incidents** (*incident response plan*, IRP) dit qui fait quoi quand un incident survient. La direction l'approuve, car il donne à certaines personnes le droit d'agir en son nom.

1. **Les niveaux** et les critères de la section précédente.
2. **Les rôles**, avec un remplaçant pour chacun.
3. **Les pouvoirs** : qui peut couper quoi, sans demander.
4. **Les contacts**, dont ceux de l'extérieur.
5. **Les premières actions** selon le type d'incident.
6. **Les obligations** de signalement et leurs délais.
7. **Les messages** préparés à l'avance.
8. **La fin** : qui déclare l'incident clos, et quand on en tire les leçons.

[Télécharger le modèle de plan de réponse](../documents/plan-de-reponse.docx)

## Les pouvoirs, avant tout le reste

À 5 h 50, un technicien veut couper un serveur. S'il se trompe, quarante camions partiront en retard. S'il attend, l'attaque gagne les autres. A-t-il le droit ?

| Décision | Peut la prendre seul | Prévient ensuite |
|---|---|---|
| Isoler un poste, suspendre un compte | Tout technicien d'astreinte | RSSI |
| Isoler un serveur essentiel | Technicien d'astreinte, si l'attaque est en cours | RSSI et directeur des opérations, tout de suite |
| Couper Internet ou un site entier | DSI ou RSSI | Directeur général |
| Arrêter les expéditions | Directeur des opérations | Directeur général |
| Parler à la presse, répondre à un attaquant, payer | Directeur général seulement | |

La deuxième ligne a fait débat pendant une heure au comité. Mieux valait cette heure-là, au calme, que celle de 5 h 50.

## Les rôles

Une même personne peut en tenir plusieurs dans une petite structure, sauf les deux premiers : celui qui dirige n'a pas le temps de réparer.

- **Le pilote** coordonne, fait les points, tranche ou fait trancher.
- **L'équipe technique** contient, cherche, répare.
- **Le secrétaire** tient la **main courante** : l'heure, le fait, la décision, le nom.
- **Le juridique** suit les obligations, les contrats, la plainte.
- **La communication** prépare les messages, dont celui aux salariés.
- **Les métiers** organisent le travail sans l'outil.

## Accessible quand tout est éteint

Le plan de la PME existe en papier, dans trois lieux, et sur les téléphones des membres. Les numéros sont recopiés, car l'annuaire peut être chiffré avec le reste. Un groupe sur une application de messagerie extérieure est prêt, au cas où l'attaquant lirait les courriels.

## Les bras que vous n'avez pas

Peu d'entreprises savent enquêter sur une intrusion. Choisissez un prestataire de réponse avant d'en avoir besoin. En France, l'ANSSI qualifie certains d'entre eux (PRIS). Demandez son délai d'arrivée, son prix de nuit et ce que votre contrat d'assurance impose : beaucoup d'assureurs ont leur propre liste.

:::retenir
Le plan est court, approuvé et lisible sans informatique. Il fixe d'abord qui peut couper quoi sans demander. Séparez celui qui dirige de ceux qui réparent, tenez une main courante et choisissez vos aides extérieures à l'avance.
:::
