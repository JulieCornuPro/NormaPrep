---
ref: GOUV-14-02-02
titre: Le bénéfice, et ce que l'on ignore
validation: lu
clauses: ["ISO 27001 §6.1"]
---

« Retour sur investissement : 847 %. » Le chiffre figure dans la brochure d'un éditeur. Le directeur financier de la PME pose la feuille. Un résultat aussi précis sur un événement aussi incertain lui rend tout le reste suspect.

## Estimer la perte évitée

GOUV-08 présente la perte annuelle attendue : le coût d'un incident, multiplié par sa fréquence. Pour la surveillance des alertes, le RSSI, la DSI et le directeur financier ont estimé ensemble trois hypothèses.

| Hypothèse | Coût d'une attaque | Fréquence | Perte attendue par an | Perte évitée par an |
|---|---|---|---|---|
| Favorable | 60 000 € | Une fois en 10 ans | 6 000 € | 4 000 € |
| Centrale | 120 000 € | Une fois en 5 ans | 24 000 € | 16 000 € |
| Défavorable | 240 000 € | Une fois en 3 ans | 80 000 € | 53 000 € |

Ils supposent qu'une détection rapide évite les deux tiers de la perte. Le service coûte 20 000 € par an.

![Perte évitée par an selon trois hypothèses : 4 000, 16 000 et 53 000 euros, comparées au coût de 20 000 euros par an](../images/trois-hypotheses.png "La réponse dépend de l'hypothèse")

Le **retour sur investissement de sécurité** (*return on security investment*, ROSI) compare les deux :

- **ROSI** = (perte évitée − coût) ÷ coût

Il vaut −80 %, −20 % ou +167 %. Dans l'hypothèse centrale, le projet coûte donc un peu plus qu'il n'évite.

## Dire ce que le calcul montre

Beaucoup de RSSI auraient discrètement augmenté la fréquence. Celui de la PME présente les trois lignes, et ajoute le **point d'équilibre** : le projet se paie si une attaque à 120 000 € survient plus d'une fois tous les quatre ans.

La question devient alors discutable. La PME a subi une attaque il y a deux ans. Ses voisins de la zone d'activité aussi, pour deux d'entre eux. Chacun autour de la table peut se faire une opinion sur « une fois en quatre ans », bien mieux que sur « 847 % ».

## Ce qui ne se met pas en euros

- **L'événement rare qui coule l'entreprise.** Une moyenne annuelle le dilue. Demandez plutôt : « Pourrions-nous supporter 240 000 € en une fois ? »
- **L'obligation.** Si une loi ou un contrat l'impose, le calcul sert à choisir la manière.
- **Le revenu rendu possible.** Un client agroalimentaire demande une surveillance permanente. Son contrat apporterait 70 000 € de marge par an.
- **La sécurité des personnes**, qui ne se compare pas à un tableau.

Le troisième point change la discussion. Présentez-le séparément : ce contrat n'est pas encore signé, et la surveillance ne suffira pas à l'obtenir.

:::attention
N'additionnez pas la perte évitée de plusieurs projets qui réduisent le même risque. Si les sauvegardes ont déjà ramené l'arrêt de quatre jours à un, la surveillance ne peut pas éviter ces trois jours une seconde fois.
:::

[Télécharger le calculateur](../documents/calculateur-business-case.xlsx)

:::a-faire Vérification
Relire les trois hypothèses avec un regard de praticien : le coût d'une attaque pour une PME de 300 salariés et la réduction des deux tiers sont inventés pour l'exemple.
:::

:::retenir
Présentez trois hypothèses et le point d'équilibre, estimés avec la finance et les métiers. Un résultat moyen négatif se montre. Les événements rares, les obligations et les revenus possibles s'expliquent à part, sans gonfler le calcul.
:::
