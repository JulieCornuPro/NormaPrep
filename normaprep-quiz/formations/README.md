# Contenu des formations

Ce dossier contient le texte des formations NormaPrep, en Markdown. Les fichiers font foi : pour corriger une section, modifiez son fichier puis réimportez (NormaPrep › Formations › Importer). La progression des apprenants est conservée.

Le dossier `_exemple/` est un modèle complet, ignoré par l'import. Copiez-le pour démarrer.

## Organisation

```
formations/
  GOUV-TC/                          une formation = un produit vendu
    _formation.json
  modules/
    GOUV-02-politique/              un module = un nœud de l'arbre (nom de dossier libre)
      _module.json
      01-role-de-la-politique/      un chapitre, numéroté dans l'ordre de lecture
        _chapitre.json              optionnel : { "titre": "Rôle de la politique" }
        01-pourquoi.md              une section, numérotée
        02-contenu-minimal.md
      images/                       images citées dans le texte
      documents/                    documents téléchargeables (tous listés sur la page du module)
```

Les dossiers et fichiers dont le nom commence par `_` (hors manifestes) sont ignorés : utile pour un brouillon.

Un module peut appartenir à plusieurs formations (le socle 27001 dans les variantes Implementer et Auditor). La progression y est partagée.

## `_formation.json`

```json
{
  "formation": {
    "code": "GOUV-TC",
    "nom": "Gouvernance de la sécurité de l'information",
    "resume": "Une phrase affichée en tête de la formation.",
    "deblocage": "conseille"
  },
  "modules": ["GOUV-01", "GOUV-02", "GOUV-03"]
}
```

Le `code` ne doit pas être celui d'une certification d'examen existante.

## `_module.json`

```json
{
  "ref": "GOUV-02",
  "titre": "La politique de sécurité",
  "resume": "Une phrase affichée sur la carte du module.",
  "niveau": 2,
  "seuil": 80,
  "prerequis": ["GOUV-01"]
}
```

- `niveau` place le module sur une ligne de l'arbre (1 = fondations). Le niveau 0 s'affiche « Pour commencer » : il est réservé à une introduction.
- `prerequis` liste des `ref` de modules, éventuellement d'une autre formation. Ils sont conseillés, jamais bloquants. L'import refuse les boucles.
- `seuil` servira à l'évaluation de module (lot 2).

## Une section

```markdown
---
ref: GOUV-02-01-01
titre: Pourquoi une politique ?
validation: lu
clauses: ["27001 §5.2"]
---

Le texte, en Markdown.
```

| Clé | Rôle |
|---|---|
| `ref` | **Obligatoire et définitive.** Identifie la section d'un import à l'autre. La changer fait perdre la progression des apprenants sur cette section. |
| `titre` | Titre affiché. À défaut, la première ligne `# Titre` du texte. |
| `validation` | `lu` (défaut) : l'apprenant clique « J'ai lu ». `aucune` : terminée dès l'ouverture. `quiz` : questions formatives (lot 2, se comporte comme `lu` en attendant). |
| `clauses` | Références normatives affichées sous le titre. |

Convention de `ref` proposée : `MODULE-CHAPITRE-SECTION` (ex. `GOUV-02-01-01`), fixée à la création et jamais renumérotée ensuite, même si la section change de place.

## Mise en forme

| Écrire | Pour obtenir |
|---|---|
| `## Titre`, `### Sous-titre` | intertitres (le titre de la section est déjà affiché) |
| `**gras**`, `*italique*`, `` `code` `` | mise en valeur |
| `- point` / `1. étape` | listes ; indentez de 4 espaces pour un sous-niveau |
| `> citation` | citation |
| tableau à barres `\| a \| b \|` + `\|---\|---\|` | tableau |
| ```` ```bash ```` … ```` ``` ```` | bloc de code |
| `![texte alternatif](../images/schema.png "Légende")` seule sur sa ligne | image avec légende |
| `[le modèle](../documents/modele.docx)` | lien de téléchargement |
| `:::retenir` … `:::` | encadré (types : `retenir`, `attention`, `exemple`, `definition`, `clause`) |
| `:::clause 27001 §9.3` … `:::` | encadré avec un titre libre |
| `:::a-faire Schéma` … `:::` | travail restant (schéma à dessiner, exemple à ajouter, point à vérifier) : visible seulement en aperçu administrateur, listé sur l'écran NormaPrep › Formations |

Le HTML écrit directement dans le texte est affiché tel quel, jamais interprété.

Images et documents : chemin relatif à la section (`../images/…`) ou au module (`images/…`). Formats acceptés : png, jpg, gif, webp ; pdf, docx, xlsx, pptx, odt, ods, odp ; 20 Mo au maximum. Le SVG est refusé (il peut contenir du script) : exportez en PNG.

Les schémas à la charte se modifient dans `outils/visuels/sources/`, puis se régénèrent avec `node outils/visuels/construire.js` (PNG, ou GIF pour une animation).

Les fichiers ne passent pas par la médiathèque WordPress. Ils sont copiés dans `wp-content/uploads/normaprep-prive/` et servis seulement aux apprenants qui possèdent la formation. Sous Nginx, ajoutez une règle qui interdit l'accès direct à ce dossier :

```
location ^~ /wp-content/uploads/normaprep-prive/ { deny all; }
```

## Règles de rédaction

- Contenu original : les normes et les supports de cours servent à savoir quoi couvrir, jamais de texte à recopier. Reformulez et citez le numéro de clause.
- Les sources de travail (supports de cours, PDF de normes) ne vont pas dans ce dépôt.

## Charte de rédaction

Tirée de la relecture de GOUV-05. Elle vaut pour tous les modules.

- **Dire l'obligation clairement.** Les équipes *appliquent* une politique ; elles ne s'y « réfèrent » pas. Le verbe ne doit pas laisser croire que la règle est facultative.
- **Donner un exemple concret après chaque idée abstraite**, si possible un pour chaque cas opposé.
- **Rester cohérent d'une section à l'autre.** Un « bon » exemple doit respecter les critères enseignés plus loin : précis et vérifiable.
- **Employer le terme en usage dans le métier**, même anglais, avec une courte définition entre parenthèses : « passphrase (un mot de passe long, formé de plusieurs mots) », « descendante (Top-Down) ».
- **Situer les références françaises** (ANSSI, guide d'hygiène informatique, EBIOS RM) par rapport aux notions présentées.
- **Écrire pour un lecteur non spécialiste** : phrases courtes, sigles définis à leur première apparition, pas de tiret long.
- **Dater ce qui peut changer** (loi, version d'une norme) et renvoyer à la source officielle.

## Vérifier avant d'importer

L'écran NormaPrep › Formations liste les erreurs avant tout import ; un import n'écrit rien tant qu'il en reste une. En ligne de commande :

```
wp normaprep importer-formations --verifier
wp normaprep importer-formations --verifier --dossier=wp-content/plugins/normaprep-quiz/formations/_exemple
wp normaprep importer-formations
```
