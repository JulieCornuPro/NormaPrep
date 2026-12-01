---
ref: EX-01-02-01
titre: Encadrés, listes et documents
clauses: ["27001 §5.2", "27002 5.1"]
---

## Les encadrés

:::retenir
Un encadré commence par `:::type` et se termine par `:::`.
:::

:::clause 27001 §5.2
Pour une référence normative, le titre de l'encadré se met après le type. Reformulez toujours : ne recopiez pas le texte de la norme.
:::

Types disponibles : `retenir`, `attention`, `exemple`, `clause`, `definition`.

## Les listes

1. Une étape
2. Une autre étape
    - un détail, indenté de quatre espaces
    - un autre détail

## Les documents

Un fichier rangé dans `documents/` apparaît dans la liste des documents du module. On peut aussi le citer dans le texte : [télécharger le modèle](../documents/modele-politique.pdf).

```bash
wp normaprep importer-formations --verifier
```
