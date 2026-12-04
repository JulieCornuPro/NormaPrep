---
ref: GOUV-05-01-02
titre: La pyramide documentaire
validation: lu
clauses: ["ISO 27002 5.1"]
---

La politique générale ne suffit pas à guider le travail quotidien : elle est volontairement générale. Elle se décline donc en documents de plus en plus précis, qui forment ce qu'on appelle la pyramide documentaire.

:::a-faire Schéma
Pyramide à six niveaux, du haut vers le bas : politique générale, politiques thématiques, standards internes, socles minimaux, procédures, guides. Indiquer à droite « obligatoire » pour les cinq premiers niveaux et « facultatif » pour les guides. Une flèche verticale « du pourquoi au comment ».
:::

## Les six niveaux

| Document | Ce qu'il dit | Caractère | Approuvé par |
|---|---|---|---|
| Politique générale | Les intentions et les principes de l'organisation | Obligatoire | La direction générale |
| Politiques thématiques | Les principes sur un sujet précis : contrôle d'accès, sauvegarde, télétravail, relations avec les fournisseurs… | Obligatoire | La direction, ou un comité qu'elle désigne |
| Standards internes | Les exigences mesurables qui rendent la politique vérifiable | Obligatoire | Le responsable de la sécurité |
| Socles minimaux | Le minimum de mesures pour un type de système (poste de travail, serveur, application en ligne) | Obligatoire ; tout écart est autorisé et consigné | Le responsable de la sécurité |
| Procédures | Les étapes à suivre pour une tâche, dans l'ordre | Obligatoire | Les responsables opérationnels |
| Guides | Des conseils et bonnes pratiques | **Facultatif** | Le service qui les rédige |

L'ISO 27002 (mesure 5.1) distingue explicitement la politique générale de sécurité de l'information et les politiques « thématiques ». Une petite organisation peut regrouper ces deux premiers niveaux dans un seul document ; un groupe en aura souvent une dizaine.

## Un même sujet, du haut en bas

Suivez une exigence sur l'authentification à travers la pyramide :

1. **Politique générale** : « L'accès aux systèmes d'information est réservé aux personnes autorisées et protégé selon la sensibilité des informations. »
2. **Politique thématique de contrôle d'accès** : « Les accès à distance et les comptes à privilèges exigent une authentification renforcée. »
3. **Standard interne** : « L'authentification multifacteur est obligatoire pour tout accès depuis l'extérieur et pour tout compte d'administration. »
4. **Socle minimal du poste de travail** : chiffrement du disque, verrouillage automatique après dix minutes d'inactivité, client d'authentification installé.
5. **Procédure** : les étapes pour enrôler un nouvel arrivant dans l'authentification multifacteur.
6. **Guide** : comment choisir une passphrase (un mot de passe long, formé de plusieurs mots) facile à retenir.

Chaque niveau s'appuie sur le précédent. Un standard qui ne se rattache à aucun principe de la politique n'a pas de légitimité ; un principe que rien ne décline reste lettre morte.

Par exemple, un standard qui impose de changer de mot de passe tous les mois, sans qu'aucun principe de la politique ne le justifie, sera contesté par les équipes et personne ne pourra le défendre. À l'inverse, une politique qui affirme que « les accès à distance exigent une authentification renforcée », sans standard qui précise laquelle ni procédure pour la mettre en place, laisse chaque service faire à sa façon : en pratique, rien ne change.

## Une précision de vocabulaire

En anglais, le troisième niveau s'appelle *standard*. On le traduit souvent par « norme », ce qui crée une confusion avec les normes ISO. Ce parcours réserve le mot **norme** aux normes publiées (ISO 27001, ISO 27002…) et parle de **standard interne** pour les exigences que l'organisation se fixe.

Un référentiel externe comme le guide d'hygiène informatique de l'ANSSI n'est donc pas, en lui-même, un standard interne : c'est un recueil de recommandations, une source. Il le devient quand l'organisation décide d'en rendre les mesures obligatoires chez elle, en tout ou en partie, souvent sous la forme d'un socle minimal.

:::retenir
Ne pas respecter un standard interne, une procédure ou un socle minimal revient à ne pas respecter la politique. Seuls les guides sont facultatifs.
:::
