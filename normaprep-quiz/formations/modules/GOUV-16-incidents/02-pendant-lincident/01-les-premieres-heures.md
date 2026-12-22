---
ref: GOUV-16-02-01
titre: Les premières heures
validation: lu
clauses: ["ISO 27001 A.5.26", "ISO 27001 A.5.28", "NIS2 art. 21"]
---

Jeudi, 5 h 40. Le prestataire de surveillance appelle l'astreinte de la PME : des fichiers changent de nom sur deux serveurs, dont celui qui planifie les tournées. Quarante camions doivent partir à partir de 7 heures.

## Six temps

| Phase | But | Ce jour-là |
|---|---|---|
| Préparer | Être prêt | Le plan, les copies isolées, l'exercice de l'automne |
| Détecter et qualifier | Comprendre l'ampleur | Deux serveurs touchés ; niveau majeur |
| Contenir | Arrêter la propagation | Les deux serveurs sont isolés du réseau |
| Éliminer | Supprimer l'accès de l'attaquant et sa cause | Comptes suspendus, poste d'entrée retrouvé |
| Rétablir | Reprendre sans risque | Restauration, contrôle, surveillance renforcée |
| Apprendre | Ne pas revivre la même chose | Réunion dix jours plus tard |

Dans la réalité, ces temps se chevauchent. L'ordre garde pourtant son importance. On contient avant de réparer : restaurer un serveur pendant que l'attaquant est encore là revient à le lui rendre.

![Animation : 5 h 40, l'alerte ; 5 h 52, deux serveurs isolés ; 6 h 25, incident majeur et appel du directeur général ; 7 h, premier point ; 7 h 30, 26 camions partent avec des feuilles de route imprimées](../images/les-premieres-heures.gif "De l'alerte au départ des premiers camions")

## Isoler sans éteindre

Le réflexe naturel est d'appuyer sur le bouton. L'ANSSI conseille de déconnecter la machine du réseau sans l'éteindre. La mémoire peut contenir des traces utiles à l'enquête, parfois de quoi retrouver les fichiers, et elle s'efface à l'arrêt.

Notez qui a touché à quoi, et à quelle heure. Conservez les journaux et une copie des disques avant de réinstaller. Sans cela, l'enquête et la plainte reposeront sur des souvenirs.

## Ce que fait la direction

![Deux équipes : l'équipe technique contient, cherche et répare ; la direction protège les personnes, fixe la priorité, décide et parle. Le pilote fait le lien toutes les deux heures](../images/deux-equipes.png "Chacun son travail, un seul lien")

À 7 heures, le directeur général rejoint le premier point. Il pose quatre questions.

1. **Quelqu'un est-il en danger ?** Un portail bloqué, un chariot guidé par l'informatique, une alarme muette.
2. **Qu'est-ce qui s'arrête, et pour combien de temps ?**
3. **Est-ce que cela s'étend encore ?**
4. **Que devez-vous me faire décider, et avant quelle heure ?**

Il évite « À qui la faute ? » et « C'est réparé quand ? » toutes les dix minutes. Un rythme fixe, un point toutes les deux heures, laisse l'équipe travailler.

La direction a aussi un rôle très concret : faire venir de quoi manger, organiser les relais et renvoyer chez elle la personne qui travaille depuis quatorze heures. Les erreurs graves arrivent souvent la deuxième nuit.

## La suite de la journée

À 7 h 30, 26 camions sur 40 partent avec les feuilles de route imprimées la veille au soir, une habitude prise après la première attaque. Les 14 autres partent à midi, avec des tournées refaites à la main. L'application redémarre le vendredi à 4 heures, un peu plus de vingt-deux heures après l'alerte.

:::retenir
On contient d'abord, on répare ensuite. Isolez les machines sans les éteindre et tenez la main courante. La direction s'occupe des personnes, des priorités, des décisions et des messages, avec des points à heure fixe.
:::
