---
ref: GOUV-03-03-01
titre: Risque initial, risque résiduel
validation: lu
clauses: ["ISO 27001 §6.1.3", "ISO 27005"]
---

La PME de logistique a dépensé 40 000 € pour ses sauvegardes et ajouté un second facteur sur ses accès à distance. Le directeur général demande si elle est maintenant à l'abri d'un rançongiciel. Non : le risque a baissé, et il en reste une partie.

## Deux mesures du même risque

On estime un risque avec deux notes. La **gravité** (G) mesure les conséquences ; la **vraisemblance** (V) mesure la probabilité que le scénario se réalise. Chacune va de 1 à 4. Le module sur la gouvernance du risque explique comment construire ces échelles.

| Moment | Gravité | Vraisemblance | Niveau |
|---|---|---|---|
| Avant les nouvelles mesures : **risque initial** | G4 : quatre jours d'arrêt, survie menacée | V3 : un simple mot de passe à deviner | Élevé |
| Après le second facteur sur les accès à distance | G4 | V2 : l'attaquant doit viser l'entreprise et contourner le second facteur | Élevé |
| Après des sauvegardes isolées et testées : **risque résiduel** | G3 : une journée d'arrêt | V2 | Moyen |

![Animation : sur une grille de gravité et de vraisemblance, le risque passe d'élevé à moyen. Le second facteur réduit la vraisemblance, les sauvegardes testées réduisent la gravité](../images/du-risque-initial-au-residuel.gif "Chaque mesure déplace le risque dans une direction")

Chaque mesure agit sur un axe. Le second facteur rend l'attaque plus difficile et ne change rien aux dégâts si elle réussit. Les sauvegardes raccourcissent l'arrêt, sans gêner l'attaquant. C'est pour cela que l'on combine souvent les deux.

## Initial par rapport à quoi ?

Trois expressions circulent, et elles se mélangent facilement.

| Expression | Mesures prises en compte |
|---|---|
| Risque inhérent, ou brut (*inherent risk*) | Aucune : on imagine l'organisation sans protection |
| Risque initial, ou actuel (*current risk*) | Celles qui existent et fonctionnent aujourd'hui |
| Risque résiduel (*residual risk*) | Celles d'aujourd'hui, plus celles qu'on a décidé d'ajouter |

Dans ce parcours, « initial » désigne le risque avec les mesures existantes. D'autres organisations appellent « initial » le risque inhérent. Avant de comparer deux registres, demandez quelles mesures étaient comptées.

:::attention
Un risque résiduel calculé avec des mesures prévues est une promesse. Tant que le second facteur n'est pas en service, le risque actuel reste le risque initial. Le registre doit montrer les deux, avec la date de mise en service.
:::

## Que faire de ce qui reste

Le risque résiduel n'atteint jamais zéro. Trois suites sont possibles : l'accepter, ajouter une mesure, ou renoncer à l'activité. La décision appartient au propriétaire du risque ou à la direction, selon le niveau. L'ISO 27001 demande d'ailleurs que les propriétaires des risques approuvent le plan de traitement et acceptent les risques résiduels (clause 6.1.3).

Dans l'exemple, un risque moyen peut être accepté par le directeur des opérations, avec une justification écrite. Il le revoit chaque année, ou plus tôt si une attaque touche une entreprise comparable.

:::retenir
Le risque initial tient compte des mesures existantes, le risque résiduel de celles qu'on ajoute. Une mesure réduit la vraisemblance, la gravité ou les deux, et il reste toujours quelque chose à accepter par la personne habilitée.
:::
