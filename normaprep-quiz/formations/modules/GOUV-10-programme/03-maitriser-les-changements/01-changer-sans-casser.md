---
ref: GOUV-10-03-01
titre: Changer sans casser
validation: lu
clauses: ["ISO 27001 A.8.32"]
---

Jeudi, 16 heures. Un technicien modifie une règle du pare-feu pour aider un collègue. « Deux minutes, sans risque. » À 17 heures, les étiquettes d'expédition ne s'impriment plus. L'équipe cherche une panne d'imprimante jusqu'à 21 heures. Le technicien, parti à 16 h 30, n'avait prévenu personne.

Beaucoup d'interruptions viennent d'un changement ordinaire, fait de bonne foi. La **gestion des changements** (*change management*) évite surtout deux choses : la surprise, et l'impossibilité de revenir en arrière.

## Cinq questions avant d'agir

1. Que change-t-on, et pourquoi ?
2. Qu'est-ce qui pourrait s'arrêter, et qui serait touché ?
3. L'a-t-on essayé ailleurs qu'en production ?
4. Comment revient-on en arrière, et en combien de temps ?
5. Qui faut-il prévenir, et quand le fait-on ?

La quatrième compte le plus. Un **plan de retour arrière** (*rollback plan*) s'écrit avant, au calme. S'il est impossible de revenir en arrière, le changement monte d'un niveau et demande une décision plus haute.

## Quatre chemins

Tout soumettre à un comité bloquerait l'entreprise. On adapte le chemin au risque.

| Type | Exemple | Qui approuve |
|---|---|---|
| Standard | Créer un compte, remplacer un poste | Personne : la méthode a été approuvée une fois pour toutes |
| Normal | Mettre à jour l'application d'expédition | Le responsable de l'activité et la DSI |
| Majeur | Changer d'hébergeur | La direction, après avis de tous les concernés |
| Urgent | Corriger une faille en cours d'exploitation | Une personne désignée, tout de suite ; examen complet dans les jours qui suivent |

![Animation : un changement normal suit cinq étapes, demande, analyse, accord, réalisation, vérification. Si la vérification échoue, une flèche ramène à la situation de départ](../images/circuit-dun-changement.gif "Le retour arrière se prépare avant l'accord")

Les quatre laissent une trace, même les changements standards. Une ligne suffit : quoi, quand, qui.

Les grandes organisations réunissent un **comité des changements** (*change advisory board*, CAB). Dans la PME, un point de vingt minutes le mardi matin remplit ce rôle, avec la DSI, les opérations et le RSSI.

[Télécharger le registre des changements](../documents/registre-des-changements.xlsx)

## Le changement urgent

L'urgence dispense d'attendre. Elle ne dispense pas d'écrire. Fixez à l'avance qui peut décider la nuit et le week-end, et exigez une trace le lendemain.

:::attention
Comptez les changements urgents. S'ils dépassent quelques pour cent du total, soit la planification est mauvaise, soit le mot « urgent » sert à éviter le circuit.
:::

## Après le changement

Vérifiez avec un utilisateur, pas seulement avec un voyant vert. Mettez à jour l'inventaire et la documentation. Puis clôturez. Le lendemain d'un changement, la première question face à une panne devient : « qu'a-t-on modifié hier ? ». Le registre y répond en une minute.

:::retenir
Avant un changement, sachez ce qu'il touche, qui prévenir et comment revenir en arrière. Adaptez le circuit au risque : standard, normal, majeur ou urgent. Tous laissent une trace, y compris les urgences.
:::
