---
ref: GOUV-03-01-03
titre: "S'exercer : quel critère est touché ?"
validation: lu
---

Pour chacune de ces situations, trouvez le ou les critères atteints : confidentialité, intégrité, disponibilité. Certaines en touchent plusieurs.

1. Un ordinateur portable non chiffré est volé dans un train. Son contenu était sauvegardé.
2. Un salarié modifie ses heures supplémentaires dans le logiciel de paie.
3. Une inondation détruit la salle des serveurs. Les données sont dans une copie à distance, remise en service au bout de trois jours.
4. Un rançongiciel chiffre les fichiers. Les attaquants menacent en plus de publier ceux qu'ils ont copiés.
5. Un ancien salarié peut encore ouvrir sa messagerie professionnelle.
6. Une mise à jour ratée décale d'une ligne les références et les prix du catalogue.

## Les réponses

| Situation | Critère atteint | Explication |
|---|---|---|
| 1. Portable volé | Confidentialité | Sans chiffrement, le voleur peut lire le disque. La sauvegarde préserve la disponibilité des données |
| 2. Heures modifiées | Intégrité | Le salarié avait le droit de voir l'information, pas de la changer |
| 3. Inondation | Disponibilité | Les données sont intactes, mais inaccessibles pendant trois jours |
| 4. Rançongiciel | Disponibilité et confidentialité | Les fichiers sont inutilisables et une copie est entre les mains des attaquants |
| 5. Ancien salarié | Confidentialité, et peut-être intégrité | Il peut lire, mais aussi envoyer des messages au nom de l'entreprise |
| 6. Catalogue décalé | Intégrité | Le catalogue s'affiche normalement, avec des prix faux |

## Ce que l'on fait de la réponse

Prenez la quatrième situation. L'entreprise a de bonnes sauvegardes et redémarre en une journée : la disponibilité est rétablie. La copie des fichiers reste chez les attaquants, et aucune sauvegarde n'y changera rien. Une direction à qui l'on annonce « tout est restauré » croira l'affaire terminée, alors qu'il reste des clients à prévenir.

Nommer les critères atteints aide à n'oublier aucune conséquence, et à choisir une protection qui répond au bon problème.

:::retenir
Un même incident peut toucher plusieurs critères. Passez-les tous les trois en revue avant d'annoncer que la situation est réglée.
:::
