---
ref: GOUV-02-02-01
titre: Quels comités, pour décider quoi ?
validation: lu
clauses: ["NIS2 art. 20", "ISO 27001 §9.3"]
---

Un comité se justifie par les décisions qu'il prend. Avant d'en créer un, listez ces décisions ; si elles se prennent déjà ailleurs, ajoutez un point à l'ordre du jour existant.

Une entreprise de 2 000 personnes a créé un comité de sécurité, un comité des risques numériques, un comité cloud et un comité de conformité. Les mêmes huit personnes siègent partout. Le choix d'un nouveau fournisseur est passé par trois comités en deux mois, chacun attendant l'avis du suivant.

## Les niveaux utiles

| Instance | Ce qu'elle décide | Qui y siège | Rythme courant |
|---|---|---|---|
| Conseil d'administration, ou organe qui en tient lieu | Les orientations, l'appétit pour le risque, l'approbation des mesures exigée par NIS2 | Administrateurs ; le RSSI y est entendu | Une à deux fois par an, et après un incident majeur |
| Comité de direction | Le budget, les priorités, l'acceptation des risques élevés | Dirigeants, avec le RSSI sur ces points | Chaque trimestre |
| Comité de sécurité | Les plans d'action, les dérogations importantes, les arbitrages entre services | RSSI, DSI, métiers, juridique, ressources humaines | Tous les mois ou tous les deux mois |
| Comité de projet | Les choix de sécurité d'un projet précis | Commanditaire, chef de projet, technique, sécurité | Selon le projet |

Les grands groupes ajoutent souvent un comité stratégique du numérique, qui conseille le conseil sur les investissements, ainsi que des comités d'audit et des risques issus du conseil.

## Dans une petite structure

La PME de logistique n'a créé aucun comité. Elle a réservé quarante-cinq minutes par trimestre dans son comité de direction, avec le RSSI à temps partagé et le directeur des opérations. Tout ce qui demande une décision passe là. Entre deux séances, le RSSI et le responsable informatique font le point chaque semaine, sans formalité.

## L'escalade

Certaines questions dépassent le niveau où elles se posent. L'**escalade** est le chemin prévu pour les faire monter, avec un délai.

:::exemple Une migration bloquée
Le comité de projet de la nouvelle application d'expédition découvre que le fournisseur refuse tout audit de sécurité. Il n'a pas le pouvoir d'accepter ce risque. Il transmet le sujet au comité de sécurité, qui étudie deux options et leur coût. Le risque étant élevé, le comité de direction tranche dans les dix jours : le contrat est signé avec une clause d'audit, au prix d'un mois de retard. La décision redescend au comité de projet, qui l'applique.
:::

![Animation : une question part du comité de projet, monte au comité de sécurité puis au comité de direction, et la décision redescend jusqu'au projet](../images/escalade.gif "Une question monte, une décision redescend")

Une escalade réussie se reconnaît au retour : la réponse revient à ceux qui ont posé la question, dans le délai annoncé.

:::retenir
Créez un comité pour les décisions qu'il prendra. Trois niveaux suffisent le plus souvent : la direction, un comité de sécurité, les projets. Une règle d'escalade fixe ce qui monte, à qui et sous quel délai.
:::
