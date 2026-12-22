---
ref: GOUV-17-01-01
titre: L'analyse d'impact sur l'activité
validation: lu
clauses: ["ISO 22301 §8.2", "ISO 27001 A.5.30", "NIS2 art. 21"]
---

« Tout est prioritaire. » La directrice d'une imprimerie le répète à chaque chef de service venu défendre le sien. Un orage coupe le courant pendant deux jours. L'équipe remet d'abord en route la messagerie, puis le site web. Les bulletins de vote d'une commune attendaient sur la troisième machine.

## Poser la question par activité

L'**analyse d'impact sur l'activité** (*business impact analysis*, BIA) cherche ce qui arrive quand une activité s'arrête, et au bout de combien de temps cela devient grave. Elle parle d'activités : livrer, payer, soigner. Les logiciels viennent après.

Trois questions guident l'entretien avec chaque responsable.

1. Que se passe-t-il après quatre heures, un jour, trois jours, une semaine ?
2. À partir de quand le dommage devient-il inacceptable ?
3. De quoi avez-vous besoin pour reprendre, même à moitié ?

## Le dommage grandit rarement en ligne droite

![Coût cumulé de l'arrêt des expéditions : 10 000 euros après un jour, 30 000 après deux, 70 000 après trois, 120 000 après quatre](../images/le-cout-par-jour.png "Relevé pendant la première attaque")

Le premier jour, la PME de logistique rattrape. Le deuxième, les pénalités commencent. Le troisième, un client appelle un concurrent. Deux jours d'arrêt lui coûtent trois fois plus qu'un seul.

L'argent n'est qu'un des dommages. Regardez aussi la sécurité des personnes, les obligations légales, les engagements envers les clients et la réputation. Un seul suffit à classer une activité en tête.

## Le résultat dans la PME

| Activité | Devient inacceptable après | Pourquoi |
|---|---|---|
| Suivi des températures des produits frais | 2 heures | Marchandise perdue, risque sanitaire |
| Expéditions | 24 heures | Pénalités, puis perte de clients |
| Paie | 3 jours | Salariés sans revenu ; dépend de la date |
| Facturation | 5 jours | Trésorerie |
| Site internet | 10 jours | Gêne limitée |

La première ligne a surpris tout le monde. Le système de température ne figurait dans aucune liste d'applications essentielles : il appartient à l'équipe du quai, qui n'avait jamais été interrogée.

## Les dépendances cachées

Pour chaque activité, demandez ce qu'il faut en personnes, locaux, outils, informations et fournisseurs. Descendez d'un cran. Les expéditions dépendent de la planification, qui dépend du réseau, qui dépend d'un opérateur et d'une armoire électrique au sous-sol.

Une ressource peu visible peut en bloquer cinq autres. L'annuaire des comptes n'expédie aucun colis. Sans lui, personne ne se connecte.

## Mener l'exercice

Comptez une heure par responsable, puis une réunion commune. Chacun y découvre les réponses des autres, et les « deux heures » deviennent souvent « une journée ». La direction tranche les désaccords et approuve l'ordre final.

Notez aussi les **périodes critiques**. La paie peut attendre trois jours le 10 du mois, et aucun le 28. Les expéditions de novembre ne ressemblent pas à celles d'août.

[Télécharger l'analyse d'impact](../documents/analyse-dimpact.xlsx)

:::a-faire Vérification
Comparer les durées et les coûts de l'exemple avec une analyse d'impact que vous avez menée, et les ajuster si nécessaire.
:::

:::retenir
Interrogez les responsables d'activité sur les effets d'un arrêt dans le temps. Fixez le moment où il devient inacceptable, cherchez les dépendances et les périodes critiques. La direction approuve l'ordre de priorité.
:::
