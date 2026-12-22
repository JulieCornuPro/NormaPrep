---
ref: GOUV-12-03-02
titre: Quand le fournisseur est attaqué
validation: lu
clauses: ["ISO 27001 A.5.24", "ISO 27001 A.5.26", "NIS2 art. 23"]
---

Mardi, 7 h 50. Un article annonce que l'éditeur de l'application d'expédition a été piraté pendant la nuit. À la PME, tout fonctionne. L'éditeur ne répond pas au téléphone. Faut-il couper la connexion, au risque d'arrêter les camions sans raison ?

## La première journée

![Animation : à 8 h confirmer, à 8 h 30 isoler les accès du fournisseur, à 10 h changer les secrets partagés, à 14 h mesurer et prévenir, puis rouvrir seulement avec des preuves](../images/la-premiere-journee.gif "Une journée type, à adapter")

**Confirmer.** Appeler le contact d'urgence, consulter le site de l'éditeur et le CERT-FR. Ne pas attendre une certitude complète pour agir sur ce qui est réversible.

**Isoler.** Fermer d'abord les accès du fournisseur vers l'entreprise. L'application continue de fonctionner, les techniciens distants n'entrent plus. Couper l'application elle-même est une décision du directeur des opérations.

**Changer les secrets partagés.** Mots de passe, clés et jetons confiés au fournisseur peuvent avoir été volés.

**Mesurer.** Quelles données étaient chez lui ? Y a-t-il des connexions inhabituelles depuis ses comptes ? Les journaux le diront, à condition de les avoir gardés.

**Prévenir.** La direction, puis les clients concernés selon les contrats. Selon votre situation, une déclaration aux autorités peut être obligatoire même si l'attaque a eu lieu chez quelqu'un d'autre. Les délais courent à partir du moment où vous savez.

**Rouvrir sur preuve.** « C'est réglé » ne suffit pas. Demandez ce qui s'est passé, ce qui a été corrigé, et qui l'a vérifié.

## Cinq questions au fournisseur

1. Depuis quand l'attaquant était-il présent ?
2. Nos données ou nos identifiants sont-ils concernés, oui, non, ou pas encore établi ?
3. Que devons-nous faire aujourd'hui de notre côté ?
4. Quand aurons-nous la prochaine information, même s'il n'y a rien de nouveau ?
5. Quand recevrons-nous un rapport écrit ?

« Pas encore établi » est une réponse honnête. Notez-la avec l'heure, et reposez la question.

## Attaqués à travers une mise à jour

Un attaquant peut aussi modifier un logiciel chez son éditeur. Les clients installent alors eux-mêmes le piège, avec une mise à jour officielle. En 2020, des milliers d'organisations ont ainsi reçu une version compromise du logiciel de supervision Orion, de la société SolarWinds.

Refuser les mises à jour serait pire. On limite plutôt les dégâts : un logiciel de supervision n'a pas besoin de joindre tout Internet, et ses droits peuvent être réduits.

:::exemple Ce que la PME avait préparé
La fiche de l'éditeur contient un numéro d'urgence, la liste de ses quatre accès et la procédure des bons papier. À 8 h 35, ses accès sont fermés. À 11 heures, l'éditeur confirme : seule sa facturation est touchée. Les accès rouvrent le jeudi, après la remise d'un compte rendu. Aucun camion n'a été retardé.
:::

:::a-faire Exemple vécu
Ajouter un cas réel (anonymisé) d'incident chez un fournisseur : comment vous l'avez appris, ce qui manquait pour réagir.
:::

:::retenir
Fermez vite ce qui est réversible, changez les secrets partagés, cherchez les données exposées et prévenez. Rouvrez sur preuve. Tout cela suppose une fiche prête, avec un numéro qui répond et la liste des accès.
:::
