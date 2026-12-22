---
ref: GOUV-03-01-02
titre: Fixer les besoins de chaque activité
validation: lu
clauses: ["ISO 27001 A.5.12", "ISO 27001 §6.1.2"]
---

Protéger au maximum les trois critères, pour toutes les informations, coûterait trop cher et rendrait le travail pénible. Il faut donc choisir, activité par activité, ce qui compte le plus. Ce choix revient aux métiers, qui connaissent les conséquences d'un problème.

## Des priorités différentes

| Information | Ce qui compte le plus | Pourquoi |
|---|---|---|
| Dossier d'un patient aux urgences | Disponibilité et intégrité | Un groupe sanguin introuvable ou faux met une vie en danger |
| Projet de rachat d'une entreprise | Confidentialité | Une fuite peut faire échouer l'opération |
| Écritures comptables | Intégrité | Des comptes faux trompent les associés et l'administration |
| Horaires d'ouverture sur le site web | Intégrité | L'information est publique, mais elle doit être exacte |

La dernière ligne surprend parfois. Une information publique n'a aucun besoin de confidentialité, et elle peut tout de même demander une protection.

## Quand les critères se gênent

Renforcer un critère peut en affaiblir un autre. Si l'accès au dossier patient demande trois validations, il est très confidentiel et indisponible en urgence. Certains hôpitaux prévoient pour cela un accès exceptionnel, dit « bris de glace » : le soignant entre immédiatement, son accès est enregistré, puis contrôlé après coup.

Le cas inverse existe aussi. Multiplier les copies d'un fichier améliore sa disponibilité, et chaque copie devient un endroit de plus d'où il peut fuiter.

## Une échelle simple

Demander à un responsable « votre besoin de disponibilité est-il fort ? » donne presque toujours un oui. Partez plutôt d'une conséquence.

| Niveau | Confidentialité : si l'information fuite… | Intégrité : si elle est fausse… | Disponibilité : l'activité peut s'en passer… |
|---|---|---|---|
| 1. Faible | Aucune gêne, elle est publique | L'erreur se corrige sans conséquence | Plus d'une semaine |
| 2. Modéré | Gêne interne | Du travail est à refaire | Deux à sept jours |
| 3. Fort | Un client ou un partenaire est lésé | Une mauvaise décision ou une perte d'argent | Une journée |
| 4. Très fort | L'activité ou des personnes sont en danger | L'activité ou des personnes sont en danger | Moins de quatre heures |

:::exemple Dans la PME de logistique
Le directeur des opérations note le planning des expéditions : confidentialité 2, intégrité 3, disponibilité 3. Il justifie la dernière note : « sans planning, les camions restent à quai, et la direction a fixé la limite à une journée ». La grille tarifaire, notée par la direction commerciale, obtient 3, 3 et 2.
:::

Les justifications comptent autant que les notes. Dans un an, elles permettront de savoir si le besoin a changé.

[Télécharger la grille des besoins de sécurité](../documents/besoins-de-securite.xlsx)

La grille retient la note la plus haute de chaque ligne pour faire ressortir les informations à traiter d'abord. Lisez quand même les trois notes : un 4 en disponibilité et un 4 en confidentialité appellent des protections différentes.

## Le lien avec l'ISO 27001

La norme demande d'identifier les risques liés à la perte de confidentialité, d'intégrité et de disponibilité (clause 6.1.2). Sa mesure A.5.12 prévoit de **classer** les informations selon ces besoins. Le module consacré aux actifs et aux données montre comment tenir cette classification dans la durée.

:::a-faire Exemple vécu
Ajouter un cas réel (anonymisé) où un métier et l'informatique n'avaient pas la même idée de ce qui était prioritaire.
:::

:::retenir
Les besoins en confidentialité, intégrité et disponibilité se fixent par activité, avec les métiers, à partir des conséquences d'un problème. Chaque note est accompagnée de sa raison.
:::
