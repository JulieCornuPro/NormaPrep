---
ref: GOUV-17-02-02
titre: Copies et moyens de secours
validation: lu
clauses: ["ISO 27001 A.8.13", "ISO 27001 A.8.14", "ISO 27001 A.5.30", "DORA art. 12"]
---

Une clinique vétérinaire copie ses dossiers chaque nuit depuis six ans. Le jour où le disque lâche, la restauration échoue. La copie contenait les noms des fichiers et aucun contenu, depuis une mise à jour vieille de quatorze mois.

Le détail technique revient à la DSI. La direction, elle, doit savoir poser cinq questions.

## Cinq questions sur les sauvegardes

| Question | Réponse rassurante | Réponse inquiétante |
|---|---|---|
| Combien d'heures de travail perdrions-nous ? | « Quatre au plus, comme convenu » | « Cela dépend » |
| Où sont les copies ? | « Trois exemplaires, deux supports, un hors du site » | « Sur le serveur d'à côté » |
| Un attaquant administrateur peut-il les effacer ? | « Non, une copie est hors ligne ou verrouillée » | « Il lui faudrait le mot de passe » |
| Jusqu'où peut-on remonter ? | « Trois mois » | « Une semaine » |
| Quand avez-vous restauré pour la dernière fois ? | « En janvier, en quinze heures ; voici le compte rendu » | « Les copies sont vertes » |

La deuxième réponse porte un nom, la **règle 3-2-1**. On y ajoute aujourd'hui une copie hors ligne ou impossible à modifier, à cause des rançongiciels.

La quatrième question compte plus qu'on ne le croit. Un attaquant présent depuis trois semaines se trouve dans toutes les copies de la semaine.

## Trois façons de copier

- **Complète :** tout, à chaque fois. Longue à faire, simple à restaurer.
- **Différentielle :** ce qui a changé depuis la dernière complète. Il faut deux jeux pour restaurer.
- **Incrémentielle :** ce qui a changé depuis la dernière copie. Rapide à faire, plus longue à restaurer, car il faut toute la chaîne.

La plupart des outils combinent les trois. Pour vous, une seule conséquence : un choix qui accélère la copie peut ralentir la reprise.

## Où redémarrer ?

| Moyen de secours | Ce qui est prêt | Reprise en | Coût |
|---|---|---|---|
| Site miroir (*mirrored site*) | Tout, données comprises, en continu | Minutes | Très élevé |
| Site chaud (*hot site*) | Matériel et logiciels ; les données sont à restaurer | Heures | Élevé |
| Site tiède (*warm site*) | Une partie du matériel | Un à plusieurs jours | Moyen |
| Site froid (*cold site*) | Un local, du courant, un réseau | Jours ou semaines | Faible |
| Service dans le nuage | Selon le contrat | Minutes à jours | Variable, à l'usage |

Partez de votre objectif de reprise, et prenez le moyen le moins cher qui le respecte. Une même entreprise en utilise souvent plusieurs. La PME a choisi le nuage pour la planification, et rien du tout pour son site internet.

## Le nuage ne dispense pas de copier

Un fournisseur protège sa plateforme. Si un salarié efface un dossier ou si un compte est volé, la suppression est fidèlement reproduite partout. Lisez le contrat : qui copie, combien de temps, et qui restaure ? GOUV-12 détaille la répartition.

Pour les entités financières, DORA fixe des exigences précises sur les copies et la restauration, dont des systèmes de restauration séparés du système d'origine (article 12).

:::retenir
Demandez combien de données seraient perdues, où sont les copies, si un attaquant peut les effacer, jusqu'où l'on remonte et quand on a restauré pour la dernière fois. Choisissez le moyen de secours le moins cher qui respecte l'objectif de reprise.
:::
