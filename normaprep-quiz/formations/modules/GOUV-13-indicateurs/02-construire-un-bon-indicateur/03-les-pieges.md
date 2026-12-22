---
ref: GOUV-13-02-03
titre: Les pièges des chiffres
validation: lu
clauses: ["ISO 27001 §9.1"]
---

« En moyenne, nos interruptions durent onze heures. » Dans la PME, dix interruptions ont eu lieu en un an. Neuf ont duré trois heures ou moins. La dixième a été l'attaque, avec quatre jours d'arrêt. Aucune n'a duré onze heures.

![Dix interruptions dans l'année : neuf durent de une à trois heures, la dernière 96 heures. La moyenne est de 11 heures, la médiane de 2 heures](../images/la-moyenne-cache.png "La moyenne ne ressemble à aucun incident")

## La moyenne seule

La **médiane** partage les cas en deux moitiés : ici, deux heures. Elle décrit l'interruption ordinaire. Le **maximum**, 96 heures, décrit celle qui menace l'entreprise. Donnez les deux, et gardez la moyenne pour les séries régulières.

## Le pourcentage sans total

« 75 % des fournisseurs essentiels ont été évalués. » Sur quatre fournisseurs, il en manque un. Sur deux cents, il en manque cinquante. Écrivez toujours le nombre à côté : 3 sur 4.

Avec de petits nombres, une seule unité change tout. Passer de 3 à 4 fournisseurs évalués fait bondir le taux de 25 points, sans que ce soit un exploit.

## Le total qui bouge

Un nouvel outil analyse aussi les serveurs du second site. Le nombre de vulnérabilités passe de 120 à 300. La situation n'a pas empiré, on la voit mieux. Rapportez le nombre à la quantité de machines analysées, et signalez l'extension.

L'inverse est plus dangereux : un chiffre qui s'améliore parce que des appareils ont disparu de la mesure.

## Le chiffre devenu objectif

Quand une prime dépend d'un indicateur, les gens améliorent l'indicateur. Un support évalué sur sa vitesse ferme les demandes sans les résoudre, et les salariés en ouvrent une seconde. On appelle ce phénomène la **loi de Goodhart**.

Deux parades : associer des indicateurs qui se surveillent mutuellement, comme le délai et la part de demandes rouvertes ; ne pas lier une rémunération à un seul chiffre de sécurité.

## Le vert rassurant

Une couleur cache un choix. Qui a décidé que 88 % était vert ? Affichez la valeur et le seuil à côté. Un voyant doit aussi porter un mot, « alerte » ou « conforme », pour les personnes qui distinguent mal les couleurs et pour les impressions en noir et blanc.

## Deux courbes qui se ressemblent

Les incidents baissent depuis l'achat d'un outil. Ils baissent peut-être grâce à lui, ou parce que l'été est calme, ou parce que plus personne ne les déclare. Cherchez une autre explication avant d'annoncer une cause.

:::a-faire Exemple vécu
Ajouter un chiffre réel (anonymisé) qui a trompé un comité, et la façon dont l'erreur a été découverte.
:::

:::retenir
Accompagnez la moyenne d'une médiane et d'un maximum, et le pourcentage de son total. Vérifiez ce qui a changé dans la mesure avant de féliciter ou d'accuser. Un chiffre qui devient objectif sera optimisé, parfois contre son but.
:::
