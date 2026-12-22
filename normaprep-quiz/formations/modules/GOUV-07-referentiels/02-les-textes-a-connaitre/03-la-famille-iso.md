---
ref: GOUV-07-02-03
titre: La famille ISO 27000
validation: lu
clauses: ["ISO 27001", "ISO 27002", "ISO 27005", "ISO 27014", "ISO 22301"]
---

Un consultant propose à la PME « une certification ISO 27002 ». Personne ne relève. Cette certification n'existe pas : l'ISO 27002 est un guide. Connaître le rôle de chaque norme évite d'acheter ce genre de promesse.

## Qui fait quoi

![La famille ISO : la 27001 au centre, certifiable, entourée de la 27002 pour les mesures, la 27005 pour les risques, la 27014 pour la gouvernance, et reliée à la 22301 pour la continuité, elle aussi certifiable](../images/la-famille-iso.png "Une norme que l'on certifie, des normes qui l'expliquent")

| Norme | À quoi elle sert | Certification d'une organisation ? |
|---|---|---|
| ISO/IEC 27001 | Fixe les exigences d'un système de management de la sécurité | Oui |
| ISO/IEC 27002 | Explique comment mettre en œuvre les mesures | Non |
| ISO/IEC 27005 | Guide la gestion des risques de sécurité | Non |
| ISO/IEC 27014 | Décrit la gouvernance de la sécurité | Non |
| ISO/IEC 27035 | Guide la gestion des incidents | Non |
| ISO 22301 | Fixe les exigences d'un système de management de la continuité d'activité | Oui |

L'ISO 22301 appartient à une autre famille, mais elle partage la structure de l'ISO 27001 : contexte, leadership, planification, support, fonctionnement, évaluation, amélioration. Une entreprise qui possède l'une a déjà une partie du travail pour l'autre.

## Un système de management

L'ISO 27001 porte sur un **système de management de la sécurité de l'information** (SMSI, *ISMS* en anglais) : l'ensemble des règles, des rôles, des moyens et des contrôles par lesquels une organisation gère sa sécurité et l'améliore.

Elle se lit en deux parties.

- **Les clauses 4 à 10** contiennent les exigences. Toutes s'appliquent à celui qui veut le certificat.
- **L'annexe A** propose 93 mesures, réparties en quatre thèmes : organisation (37), personnes (8), locaux (14), technologie (34). On retient celles que les risques justifient.

Le document qui dit quelles mesures sont retenues ou écartées, et pour quelle raison, s'appelle la **déclaration d'applicabilité** (*Statement of Applicability*).

## Ce que dit un certificat

Un organisme indépendant audite le système. En France, son accréditation vient en général du Cofrac. Le certificat vaut trois ans, avec un audit de surveillance chaque année.

Lisez toujours le **périmètre** écrit dessus.

:::exemple Un certificat trop court
Un hébergeur présente son certificat ISO 27001 à la PME. Le périmètre indique : « activités du siège, service des ressources humaines ». Les centres de données, où seraient stockées les sauvegardes, n'y figurent pas. Le certificat est authentique, et il ne dit rien du service que la PME achète.
:::

Demandez aussi la déclaration d'applicabilité, ou au moins la liste des mesures exclues. Vérifiez enfin la date et l'organisme.

:::attention
Un certificat atteste que l'organisation gère sa sécurité selon la norme. Il ne garantit pas l'absence d'incident. Un fournisseur certifié peut être attaqué ; il devrait savoir réagir.
:::

## Se procurer les textes

Les normes ISO sont payantes et protégées par le droit d'auteur. On les achète auprès de l'ISO ou de l'AFNOR. Une copie reçue par courriel ou trouvée en ligne pose un problème de droit, et elle est souvent périmée.

:::retenir
L'ISO 27001 fixe des exigences et peut être certifiée ; les 27002, 27005 et 27014 l'éclairent. Devant un certificat, lisez le périmètre, la date, l'organisme et les mesures exclues.
:::
