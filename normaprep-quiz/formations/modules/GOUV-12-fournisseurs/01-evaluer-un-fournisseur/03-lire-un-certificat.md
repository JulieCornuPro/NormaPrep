---
ref: GOUV-12-01-03
titre: Lire un certificat ou un rapport d'audit
validation: lu
clauses: ["ISO 27001 A.5.22"]
---

« Nous sommes certifiés ISO 27001. » Le commercial montre le logo. L'acheteuse de la PME demande le certificat lui-même. On y lit : « Activités de support client, site de Lille. » Le service qu'elle achète est développé à Nantes et hébergé ailleurs.

Le certificat est authentique. Il parle d'autre chose.

## Quatre vérifications, cinq minutes

1. **Le périmètre** couvre-t-il le service acheté ?
2. **Les dates** : est-il encore valable ?
3. **L'émetteur** : l'organisme est-il accrédité, par le COFRAC en France ou un équivalent ?
4. **Les exclusions** : la **déclaration d'applicabilité** (*statement of applicability*, SoA) indique quelles mesures le fournisseur applique, et lesquelles il a écartées. Demandez-la, au moins en version résumée.

## Ce que prouve chaque document

![Cinq documents classés selon ce qu'ils prouvent : plaquette, questionnaire, certificat ISO 27001, rapport SOC 2 de type 1, rapport SOC 2 de type 2](../images/que-prouve-ce-document.png "Plus la barre est longue, plus la preuve est solide")

| Document | Ce qu'il dit | Ce qu'il ne dit pas |
|---|---|---|
| Certificat ISO 27001 | Un système de gestion de la sécurité existe et il est audité chaque année | Que tel réglage précis protège vos données |
| Rapport **SOC 2 type 1** | Les mesures étaient bien conçues à une date donnée | Qu'elles ont fonctionné ensuite |
| Rapport **SOC 2 type 2** | Elles ont fonctionné sur une période, souvent six à douze mois | Ce qui s'est passé après la période |
| Rapport **SOC 1** | Les mesures qui touchent aux comptes de vos clients, utile pour la paie | La sécurité en général |
| Synthèse d'un test d'intrusion | Des spécialistes ont essayé d'entrer, à telle date | Que tout a été testé |
| Qualification SecNumCloud | L'ANSSI a qualifié ce service cloud précis | Que vos propres réglages sont bons |

Les rapports **SOC** (*System and Organization Controls*) viennent des États-Unis. Un auditeur indépendant y décrit les mesures d'un prestataire. Ils contiennent des détails sensibles et se lisent sous accord de confidentialité. Le SOC 3 en est un résumé public.

## Lire un SOC 2 sans tout lire

Un tel rapport compte souvent plus de cent pages. Quatre passages suffisent pour commencer :

- l'**opinion** de l'auditeur : avec ou sans réserve ;
- la **période** couverte, et ce qui s'est passé depuis ;
- les **exceptions** : les cas où une mesure n'a pas fonctionné, avec la réponse du prestataire ;
- les **mesures attendues du client** (*complementary user entity controls*). Cette liste vous concerne. Si le rapport suppose que vous retirez vous-même les comptes de vos anciens salariés, personne d'autre ne le fera.

:::exemple Une exception utile
Le rapport de l'hébergeur de la PME indique que, sur 25 départs examinés, 3 comptes ont été fermés avec plus de dix jours de retard. L'hébergeur a depuis automatisé la fermeture. La PME ne change pas de prestataire pour autant. Elle demande une preuve au prochain point annuel.
:::

:::retenir
Vérifiez le périmètre, les dates, l'émetteur et les exclusions. Un type 1 décrit une conception, un type 2 un fonctionnement dans la durée. Cherchez aussi ce que le rapport attend de vous.
:::
