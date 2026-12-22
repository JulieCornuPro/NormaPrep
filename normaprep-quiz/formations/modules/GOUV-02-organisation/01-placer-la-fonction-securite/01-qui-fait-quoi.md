---
ref: GOUV-02-01-01
titre: Qui fait quoi dans la sécurité ?
validation: lu
clauses: ["ISO 27001 §5.3", "ISO 27001 A.5.2"]
---

Six mois après la cyberattaque racontée dans le module précédent, la PME de logistique découvre qu'un correctif de sécurité manque depuis cinq mois sur son application d'expédition. Le responsable informatique pensait que l'éditeur l'installait. L'éditeur renvoie au contrat, qui prévoit la fourniture des correctifs mais pas leur installation. Le directeur des opérations, dont toute l'activité dépend de cette application, n'en avait jamais entendu parler.

Chacun avait fait son travail tel qu'il le comprenait, et l'installation n'était attribuée à personne.

## Les principaux rôles

| Rôle | Ce qu'on attend de lui | Dans la PME de logistique |
|---|---|---|
| Direction | Fixe les priorités, accorde les moyens, accepte les risques majeurs | Le directeur général et le comité de direction |
| Responsable de la sécurité des systèmes d'information (RSSI) | Propose la stratégie de sécurité, organise la gestion des risques, conseille et alerte | Un RSSI à temps partagé, arrivé après l'attaque, deux jours par semaine |
| Direction des systèmes d'information (DSI) | Fait fonctionner l'informatique et met en place les mesures techniques | Le responsable informatique et ses deux techniciens |
| Responsables métiers | Disent ce qui compte pour leur activité, décident des risques qui la concernent | Le directeur des opérations, propriétaire du système d'expédition |
| Audit interne | Vérifie, sans avoir participé à ce qu'il contrôle | Un cabinet externe, une fois par an |
| Salariés et prestataires | Appliquent les règles et signalent ce qui leur paraît anormal | Tous, conducteurs compris |

Dans une grande entreprise, la fonction sécurité emploie aussi des spécialistes : analystes qui surveillent les alertes au sein d'un SOC (*security operations center*, le centre de surveillance), ingénieurs, architectes, responsables de la réponse aux incidents. Les rôles du tableau restent les mêmes.

## Quand une personne tient plusieurs rôles

La PME compte 300 salariés et aucun RSSI à plein temps. Une même personne peut tenir plusieurs rôles, et un rôle peut être confié à un prestataire. Deux précautions s'imposent alors :

- écrire quel rôle la personne exerce, avec le temps prévu ; « le responsable informatique s'occupe aussi de la sécurité » ne dit ni ce qu'il doit faire, ni quand ;
- éviter qu'une personne contrôle son propre travail, comme le détaille la troisième section de ce chapitre.

Un RSSI externalisé conseille et organise ; la direction et les métiers continuent de décider.

:::clause ISO 27001, clause 5.3
La direction veille à ce que les responsabilités et les autorités des rôles liés à la sécurité soient attribuées et communiquées. Elle désigne notamment qui s'assure que le système de management est conforme à la norme, et qui lui rend compte de ses performances.
:::

L'autorité compte autant que la responsabilité. Un responsable chargé de faire corriger les failles en trente jours, mais qui ne peut imposer aucun arrêt de serveur, portera un échec sans avoir pu l'éviter.

:::a-faire Exemple vécu
Raconter une situation réelle (anonymisée) où une tâche de sécurité n'était attribuée à personne, et comment on s'en est aperçu.
:::

:::retenir
La direction décide, le RSSI organise et conseille, la DSI met en place, les métiers portent leurs risques, l'audit vérifie. Chaque rôle est attribué par écrit, avec l'autorité et le temps nécessaires.
:::
