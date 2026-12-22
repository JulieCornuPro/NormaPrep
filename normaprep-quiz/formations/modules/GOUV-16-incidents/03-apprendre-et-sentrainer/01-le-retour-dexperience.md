---
ref: GOUV-16-03-01
titre: Le retour d'expérience
validation: lu
clauses: ["ISO 27001 A.5.27", "ISO 27001 §10.2", "DORA art. 13"]
---

Dix jours après l'attaque, la PME réunit douze personnes pendant deux heures. Le directeur général ouvre la séance : « Nous avons livré le jour même. Je veux savoir ce qui a failli rater. »

## Reconstituer avant de juger

Le **retour d'expérience** (*lessons learned*) commence par une chronologie commune. On part de la main courante, puis chacun complète.

| Heure | Fait | Ce que l'on en tire |
|---|---|---|
| Mercredi, 17 h 05 | Un agent du quai signale une pièce jointe étrange, que son collègue vient d'ouvrir | Il a bien réagi |
| Mercredi, 17 h 05 | Le message arrive dans une boîte que personne ne lit après 17 heures | Douze heures perdues |
| Jeudi, 5 h 40 | Le prestataire voit les fichiers changer de nom | La surveillance a servi |
| Jeudi, 5 h 52 | Le technicien isole les serveurs sans demander | Le pouvoir écrit a fonctionné |
| Jeudi, 6 h 10 | La DSI ne répond pas ; l'astreinte appelle son remplaçant | La règle des dix minutes aussi |
| Jeudi, 10 h 50 | Le client agroalimentaire est prévenu, vingt-cinq minutes trop tard | Ce délai manquait dans le plan |

La première ligne change toute l'histoire. L'attaque aurait pu s'arrêter la veille.

## Sans chercher de coupable

La réunion ne parle pas de sanctions. L'employé qui a ouvert la pièce jointe est présent, et on le remercie de raconter. S'il s'était senti accusé, il aurait affirmé ne se souvenir de rien, et le signalement de 17 h 05 serait resté inconnu.

Cinq questions suffisent :

1. Que s'est-il passé, dans l'ordre ?
2. Qu'est-ce qui a bien marché, et que faut-il garder ?
3. Qu'est-ce qui a manqué, tardé ou surpris ?
4. Où avons-nous eu de la chance ?
5. Que changeons-nous, qui s'en charge et pour quand ?

La quatrième est la plus utile. Les feuilles de route imprimées la veille tenaient à l'habitude d'une seule personne. Elles deviennent une règle.

## Peu d'actions, menées au bout

La PME en retient quatre : le signalement hors horaires arrive désormais chez le prestataire de surveillance ; les délais des contrats figurent sur la première page du plan ; l'impression du soir est confiée à deux personnes ; les macros des documents reçus de l'extérieur sont bloquées. Chacune a un responsable et une date. GOUV-15 explique comment remonter à la cause et vérifier l'effet.

## Chiffrer, puis mettre à jour

| Élément | Montant |
|---|---|
| Heures supplémentaires et renforts | 9 000 € |
| Prestataire de réponse | 14 000 € |
| Pénalités et gestes commerciaux | 6 000 € |
| Total | 29 000 € |

Ce total alimente le registre des risques et le prochain business case. Il remplace une estimation par un fait. La première attaque avait arrêté les expéditions pendant quatre jours, celle-ci pendant quelques heures : la direction peut voir ce que ses 40 000 € de sauvegardes ont changé.

## Et les petits incidents ?

Dix lignes dans un registre suffisent. Une fois par trimestre, relisez-les ensemble. Cinq « erreurs d'envoi » dans le même service racontent quelque chose qu'aucune, seule, ne montrait.

[Télécharger le registre des incidents](../documents/registre-des-incidents.xlsx)

:::a-faire Exemple vécu
Ajouter un retour d'expérience réel (anonymisé), avec le détail inattendu qui a tout changé.
:::

:::retenir
Réunissez les personnes concernées dans les deux semaines. Reconstituez la chronologie sans chercher de coupable, demandez où l'on a eu de la chance et retenez peu d'actions. Chiffrez le coût réel et relisez les petits incidents par trimestre.
:::
