---
ref: GOUV-11-03-02
titre: Les changements de poste, angle mort des accès
validation: lu
clauses: ["ISO 27001 A.5.3", "ISO 27001 A.5.18", "ISO 27001 A.6.5"]
---

Laure a commencé sur les quais de la PME. Elle est passée à la facturation, puis aux achats. À chaque étape, on lui a ouvert ce qu'il fallait. Personne n'a rien retiré, puisque personne ne s'est plaint. Aujourd'hui, elle peut créer un fournisseur et payer sa facture.

Laure est parfaitement honnête. Le jour où quelqu'un vole son mot de passe, cela ne protège plus personne.

![Animation : à chaque poste, Laure reçoit de nouveaux accès et garde les anciens. Aux achats, elle cumule créer un fournisseur et payer une facture. La revue retire les accès inutiles, puis le départ les ferme tous](../images/les-acces-saccumulent.gif "Quai, facturation, achats : les accès s'additionnent")

## Ajouter et retirer dans le même geste

L'accumulation d'accès (*privilege creep*) se traite au moment du changement. La demande comporte deux listes : ce que l'on ouvre, ce que l'on ferme. L'ancien responsable signe la seconde.

Une période de transition est parfois utile, pour former le successeur. Fixez-lui une date de fin, enregistrée dans l'outil.

La **revue des accès** rattrape les oublis. Chaque trimestre, le responsable reçoit la liste de son équipe et confirme, ligne par ligne. Méfiez-vous des listes validées en quarante secondes : retirez du lot les accès ordinaires, et ne lui présentez que les droits sensibles ou inhabituels.

## Les combinaisons à éviter

| Une même personne ne devrait pas | Parce que |
|---|---|
| Créer un fournisseur et payer ses factures | Elle pourrait payer une société fictive |
| Préparer et valider un virement | Une erreur ou une fraude passe sans regard extérieur |
| Écrire un programme et le mettre en service seule | Une modification cachée resterait invisible |
| Administrer un système et effacer ses journaux | Elle pourrait supprimer ses propres traces |
| Demander un accès et l'approuver | L'approbation n'a plus de sens |

## Le risque interne

Un **risque interne** (*insider threat*) vient d'une personne qui a déjà un accès légitime. Trois cas se présentent : l'erreur, de loin la plus fréquente, le compte volé et l'acte volontaire.

Les mêmes mesures réduisent les trois : des accès limités, des tâches séparées, des traces conservées. Elles s'appliquent à tous, dirigeants et administrateurs compris. Personne n'est donc désigné comme suspect.

La surveillance individuelle est une autre affaire. Elle touche à la vie privée des salariés, doit être justifiée, proportionnée et annoncée. N'installez rien sans les ressources humaines et un avis juridique.

## Pouvoir alerter

Un salarié peut découvrir une fraude commise par son propre responsable. Il lui faut un autre chemin que la hiérarchie : une personne désignée, une adresse dédiée, une protection contre les représailles. La loi française impose une procédure de recueil des signalements à de nombreuses organisations, dont les entreprises d'au moins 50 salariés.

:::a-faire Vérification juridique
Confirmer le seuil de 50 salariés et la référence des textes (loi du 9 décembre 2016, modifiée par la loi du 21 mars 2022).
:::

:::retenir
Un changement de poste ouvre des accès et doit en fermer. Revoyez surtout les droits sensibles, et évitez qu'une personne contrôle seule une opération complète. Prévoyez un moyen d'alerter hors de la hiérarchie.
:::
