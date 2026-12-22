---
ref: GOUV-05-02-02
titre: La structure type d'une politique
validation: lu
clauses: ["ISO 27001 §5.2", "ISO 27001 §7.5"]
---

Il n'existe pas de plan imposé, mais la plupart des politiques reprennent les mêmes rubriques. Les suivre facilite la lecture, la revue et l'audit. Le modèle à télécharger en fin de section les reprend avec des consignes de rédaction.

## Les rubriques

| Rubrique | Contenu | Point d'attention |
|---|---|---|
| Identification | Titre, référence, numéro de version, date d'approbation, propriétaire, approbateur | Exigée par l'ISO 27001 (clause 7.5) pour toute information documentée |
| Historique des versions | Date, version, auteur, résumé des changements, approbateur | Permet de savoir quelle version s'appliquait à une date donnée |
| Contacts | Qui joindre pour une question ou pour signaler un incident | Une adresse fonctionnelle plutôt qu'un nom |
| Objet et objectifs | Pourquoi ce document existe, ce que l'organisation veut obtenir | La clause 5.2 attend des objectifs de sécurité ou le cadre qui permet de les fixer |
| Périmètre | Personnes, entités, sites, actifs et situations concernés | Préciser les exclusions et leur justification |
| Références | Lois, règlements, normes, contrats et autres politiques internes | Permet de retrouver l'origine d'une exigence |
| Définitions | Termes et sigles employés | Utile dès que le texte vise un public non spécialiste |
| Rôles et responsabilités | Direction, responsable de la sécurité, managers, salariés, prestataires | Des fonctions, pas des noms |
| Principes | Les engagements et les règles, regroupés par thème | Le cœur du document : des phrases courtes et vérifiables |
| Exceptions | Comment demander une dérogation, qui décide | Renvoie au processus de dérogation |
| Non-respect | Les conséquences d'un manquement | Validé avec les RH et le juridique |

## Écrire les principes

Les principes forment la partie la plus lue et la plus discutée. Chacun doit pouvoir être vérifié ; sinon, il ne protège rien et ne prouve rien.

| Formulation à éviter | Formulation vérifiable |
|---|---|
| « La sécurité est l'affaire de tous. » | « Chaque salarié signale sans délai tout incident ou comportement suspect au point de contact sécurité. » |
| « Les données sont protégées de manière appropriée. » | « Chaque information est classée selon sa sensibilité, et son niveau de protection découle de ce classement. » |
| « Les accès sont gérés rigoureusement. » | « Les droits d'accès sont attribués selon le besoin d'en connaître et revus au moins une fois par an par le responsable de chaque application. » |

La première colonne exprime une intention louable mais ne permet à personne de savoir s'il la respecte. La seconde dit qui fait quoi, et un auditeur peut le contrôler.

## Relier chaque exigence à sa source et à sa preuve

Une exigence dont personne ne connaît l'origine finit par être contestée, et une exigence que personne ne sait contrôler finit par être oubliée. Un tableau de traçabilité, tenu à côté de la politique, évite les deux.

| Exigence | Source | Responsable | Preuve attendue | Contrôle |
|---|---|---|---|---|
| Les droits d'accès sont revus au moins une fois par an | ISO 27001 A.5.18 ; contrat d'un client | Responsable de chaque application | Compte rendu de revue daté, liste des droits retirés | Vérification sur un échantillon d'applications |
| Tout incident est signalé sans délai au point de contact sécurité | NIS2 art. 23 (notification des incidents) | Chaque salarié ; responsable de la sécurité pour le suivi | Registre des incidents, avec l'heure du signalement | Comparaison entre l'heure de détection et celle du signalement |

Quand une loi ou un contrat change, ce tableau montre aussitôt quelles exigences sont touchées.

## Les deux engagements obligatoires

Pour une organisation qui vise ou maintient une certification ISO 27001, le texte doit contenir deux engagements explicites de la direction : satisfaire aux exigences applicables à la sécurité de l'information, et améliorer en continu le système de management. Ils tiennent en deux phrases, mais leur absence est une non-conformité fréquente.

[Télécharger le modèle de politique de sécurité](../documents/modele-politique-securite.docx)

:::a-faire Exemple annoté
Ajouter une capture annotée d'une vraie politique (anonymisée), en montrant une bonne et une mauvaise formulation de principe.
:::

:::retenir
Une rubrique d'identification complète, des principes vérifiables et un historique des versions tenu à jour font la différence entre une politique qui se lit et une politique qui s'audite.
:::
