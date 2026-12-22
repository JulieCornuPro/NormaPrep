---
ref: GOUV-11-01-03
titre: Construire des protections autour des personnes
validation: lu
clauses: ["ISO 27001 A.5.3", "ISO 27001 A.6.8", "NIS2 art. 21"]
---

Après l'appel de Thomas, le directeur propose de renvoyer tout le monde en formation. Le RSSI pose une autre question : pourquoi un code lu au téléphone suffisait-il pour entrer ?

## Trois niveaux de protection

| Niveau | Pour l'appel de Thomas | Effet |
|---|---|---|
| Technique | Remplacer le code par une clé ou une validation liée au bon site (*phishing-resistant MFA*) | Il n'y a plus de code à dicter |
| Organisation | Le support n'appelle jamais pour demander un code, et tout le monde le sait | La demande devient anormale |
| Personne | Raccrocher et rappeler le support au numéro habituel | L'attaque s'arrête |

Commencez par la première ligne quand elle est possible. Elle protège aussi le vendredi à 17 h 40.

## Vérifier par un autre chemin

Un geste répond à presque toutes les situations : **confirmer par un moyen que le demandeur n'a pas fourni**. On rappelle un numéro déjà connu, on passe voir la personne, on ouvre soi-même le site au lieu de cliquer.

Pour que ce geste soit possible, la direction doit l'autoriser clairement. Le directeur général de la PME l'a écrit à tous les salariés :

> Si vous recevez une demande urgente en mon nom, rappelez-moi. Je ne vous reprocherai jamais d'avoir vérifié, même si je suis pressé et même si c'était bien moi.

Deux semaines plus tard, une comptable l'a rappelé pour un virement réel. Il l'a remerciée devant le comité de direction. Les demandes de vérification ont augmenté le mois suivant.

## Ne jamais dépendre d'une seule personne

La **séparation des tâches** (*segregation of duties*, SoD) confie à deux personnes les étapes d'une opération sensible. Celle qui prépare un virement ne le valide pas. Un escroc doit alors tromper deux personnes, avec deux histoires.

Cette règle protège aussi contre la fraude interne, et contre l'erreur. Dans une petite équipe où la séparation est impossible, un contrôle après coup par le dirigeant la remplace en partie.

## Signaler doit être facile

Un message piégé arrive rarement seul. Si une personne le signale à 9 h 05, on peut le retirer des autres boîtes avant 9 h 15.

- Un seul moyen, simple : un bouton dans la messagerie, ou un numéro.
- Une réponse à chaque signalement, même courte : « C'était bien un piège, merci. »
- Aucune punition pour celui qui a cliqué et le dit tout de suite.

Le troisième point est décisif. Un salarié qui craint une sanction se tait, et l'équipe découvre l'attaque trois jours plus tard.

[Télécharger l'aide-mémoire à remettre aux salariés](../documents/aide-memoire-en-cas-de-doute.docx)

:::retenir
Protégez la personne par la technique et par des règles claires, avant de compter sur sa vigilance. Autorisez tout le monde à vérifier, y compris face au dirigeant. Un signalement rapide doit toujours être bien accueilli.
:::
