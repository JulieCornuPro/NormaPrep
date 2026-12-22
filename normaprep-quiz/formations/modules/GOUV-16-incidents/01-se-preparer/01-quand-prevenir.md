---
ref: GOUV-16-01-01
titre: Quand prévenir la direction ?
validation: lu
clauses: ["ISO 27001 A.5.24", "ISO 27001 A.5.25", "NIS2 art. 23"]
---

Dans un cabinet de recrutement, un administrateur découvre un vendredi soir que quelqu'un s'est connecté à la messagerie du directeur. Il change le mot de passe et rentre chez lui. Il en parle le mercredi suivant, « pour ne pas inquiéter tout le monde ». Entre-temps, deux clients ont payé de fausses factures.

L'administrateur n'a pas voulu cacher le problème. Personne ne lui avait dit à partir de quand il fallait appeler.

## Trois mots

- Un **événement** est un fait observé : une connexion refusée, une alerte, un message étrange. Il y en a des milliers par jour.
- Un **incident** est un événement, ou une série d'événements, qui menace réellement l'activité ou l'information. Il demande une réaction.
- Une **crise** est une situation qui dépasse l'organisation habituelle. Elle mobilise la direction pendant des jours. GOUV-17 lui est consacré.

## Une échelle à trois niveaux

![Trois niveaux de gravité : mineur, géré par l'informatique ; sérieux, le RSSI dirige et la direction est prévenue dans la journée ; majeur, le directeur général est appelé dans la demi-heure](../images/trois-niveaux.png "L'échelle affichée dans la salle informatique de la PME")

| Niveau | On le reconnaît à ceci | Qui dirige | La direction |
|---|---|---|---|
| Mineur | Une personne ou un poste, aucun effet sur l'activité | Informatique | Lit le total dans le tableau de bord |
| Sérieux | Un service est gêné, ou des informations internes ont pu être lues | RSSI | Prévenue le jour même |
| Majeur | Une activité essentielle s'arrête, des données de clients sont sorties, ou l'attaque s'étend | Directeur général, avec le RSSI | Appelée dans la demi-heure, jour et nuit |

Les critères parlent de l'activité. Un technicien fatigué, à 3 heures du matin, doit pouvoir répondre par oui ou par non.

## La règle du doute

Quand on hésite entre deux niveaux, on retient le plus élevé. On redescendra ensuite. Dans la PME, le directeur général l'a écrit lui-même : « Je préfère être réveillé dix fois pour rien. » Cette phrase vaut davantage que trois pages de procédure.

Elle engage celui qui la signe. S'il répond une seule fois avec agacement à un appel inutile, le suivant ne viendra pas.

## Qui appelle qui

L'**escalade** prévoit un nom, un numéro et un remplaçant à chaque étape. Elle prévoit aussi le silence : sans réponse au bout de dix minutes, on appelle le suivant.

Pensez aux personnes extérieures. Le prestataire qui surveille la nuit, l'hébergeur et le transporteur partenaire doivent connaître votre numéro d'astreinte, et vous le leur.

:::attention
Le niveau peut changer en une heure. Un poste infecté est mineur à 9 heures, et majeur à 10 heures s'il a servi à atteindre les serveurs. Réévaluez à chaque point de situation.
:::

:::retenir
Définissez trois niveaux avec des critères tirés de l'activité. Un incident majeur déclenche un appel immédiat, avec un remplaçant si personne ne répond. Dans le doute, retenez le niveau le plus élevé, et ne reprochez jamais un appel inutile.
:::
