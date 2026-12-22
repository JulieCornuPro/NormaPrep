---
ref: GOUV-16-02-02
titre: Trois décisions difficiles
validation: lu
clauses: ["ISO 27001 A.5.26", "ISO 27001 A.5.29", "NIS2 art. 20"]
---

Certaines décisions ne reviennent pas aux techniciens. Elles arrivent avec des informations incomplètes, et l'on vous demandera plus tard de les expliquer.

## Arrêter ce qui marche encore ?

À 6 h 40, trois applications essentielles fonctionnent toujours. Le RSSI propose de les couper par précaution, le temps de vérifier.

| | Couper | Laisser tourner |
|---|---|---|
| Si l'attaque n'y est pas | Deux heures perdues | Aucun effet |
| Si l'attaque y est | Trois applications sauvées | Des jours d'arrêt, comme la première fois |

La PME coupe pendant deux heures et vérifie. Rien. Elle les rallume. Personne n'a parlé de fausse alerte : la décision était bonne avec ce que l'on savait à 6 h 40.

La limite existe aussi dans l'autre sens. Dans un hôpital, arrêter un système peut mettre un patient en danger. La sécurité des personnes passe avant tout le reste.

## Payer la rançon ?

Une note est apparue sur le serveur : 180 000 €, soixante-douze heures. L'attaquant affirme avoir copié des fichiers.

L'ANSSI et les services d'enquête recommandent de **ne pas payer**. Leurs raisons sont pratiques :

- rien ne garantit l'outil de déchiffrement, ni qu'il fonctionne ;
- la promesse d'effacer les données volées est invérifiable ;
- l'entreprise qui paie est connue pour payer ;
- l'argent finance l'attaque suivante, et peut tomber sous le coup de sanctions internationales.

Les sauvegardes isolées changent la conversation. La PME n'a pas besoin de la clé. La menace de publication demeure, et elle se traite par le juridique et la communication.

Fixez votre position avant l'incident, avec le conseil et l'assureur. Personne ne négocie seul, et personne ne répond à la note sans l'accord du directeur général et l'avis des enquêteurs. Regardez aussi le contrat : une assurance qui couvre une rançon n'oblige pas à la payer.

## Redémarrer maintenant ?

Vendredi, 2 heures. La restauration est terminée. Le directeur des opérations veut rouvrir tout de suite. Le RSSI demande deux heures de plus. Une liste tranche, préparée à froid :

1. L'entrée de l'attaquant est connue et fermée.
2. Les comptes utilisés sont suspendus, les mots de passe concernés changés.
3. La copie restaurée date d'avant l'intrusion et a été contrôlée.
4. Quelqu'un surveille de près pendant les jours suivants.
5. Le métier a vérifié ses données : les tournées de vendredi sont justes.

Le point 3 surprend souvent. Un attaquant peut être présent depuis des semaines, et la dernière sauvegarde l'embarquer avec elle.

Le directeur des opérations décide, avec l'avis du RSSI. S'il redémarre avant d'avoir coché les cinq points, il l'écrit, avec la raison.

:::attention
Une main courante sincère protège les décideurs. « 6 h 40 : coupure de trois applications, étendue de l'attaque inconnue, décision du directeur des opérations » se défend très bien un an plus tard. Ne la réécrivez jamais après coup.
:::

:::retenir
Coupez dans le doute, sauf danger pour les personnes. Décidez à l'avance de votre position sur la rançon ; les autorités recommandent de ne pas payer. Redémarrez selon une liste écrite à froid. Notez ce que l'on savait à l'heure de chaque décision.
:::
