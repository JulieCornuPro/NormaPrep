---
ref: NP-COM-03
type: Lexique · Gestion des risques
titre: Lexique du risque
version: 1.0
module: GOUV-03
references: ISO 27000 · ISO 31000 · EBIOS RM
---

> Modèle NormaPrep. Définitions rédigées en langage courant, à partager avec les métiers. Gardez les termes utiles, ajoutez les vôtres et remplacez les exemples par des situations de votre organisation. Les définitions officielles se trouvent dans les normes citées.

# 1. Ce que l'on protège

| Terme | En anglais | Définition | Exemple |
|---|---|---|---|
| Actif | *Asset* | Ce qui a de la valeur pour l'organisation | Le fichier clients |
| Valeur métier | *Primary asset* | Activité ou information essentielle (terme d'EBIOS RM) | Préparer les expéditions |
| Bien support | *Supporting asset* | Ressource qui porte une valeur métier | Serveur, application, local, prestataire |
| Confidentialité | *Confidentiality* | Seules les personnes autorisées accèdent à l'information | Une grille tarifaire reste interne |
| Intégrité | *Integrity* | L'information est exacte et n'a pas été modifiée sans autorisation | Une adresse de livraison juste |
| Disponibilité | *Availability* | L'information est accessible au moment voulu | L'application fonctionne à l'heure des départs |
| Authenticité | *Authenticity* | L'information vient bien de l'auteur annoncé | Un ordre de virement signé par la bonne personne |
| Traçabilité | *Traceability* | On peut retrouver qui a fait quoi, et quand | Le journal des modifications d'un RIB |

# 2. Ce qui peut arriver

| Terme | En anglais | Définition | Exemple |
|---|---|---|---|
| Menace | *Threat* | Cause possible d'un dommage, volontaire ou non | Un escroc, une crue, une erreur de saisie |
| Source de risque | *Risk source* | Ce qui est à l'origine du risque ; dans EBIOS RM, un acteur et ses motivations | Un groupe criminel cherchant une rançon |
| Vulnérabilité | *Vulnerability* | Faiblesse qu'une menace peut exploiter | Un compte sans second facteur |
| Événement redouté | *Feared event* | Atteinte à une valeur métier que l'on veut éviter (EBIOS RM) | Les expéditions s'arrêtent plus d'une journée |
| Conséquence, impact | *Consequence, impact* | Effet sur l'organisation ou sur des tiers | Pénalités, clients perdus |
| Incident | *Incident* | Événement survenu qui porte atteinte à l'information ou à l'activité | Une clé USB perdue mardi dernier |
| Risque | *Risk* | Possibilité qu'une menace exploite une vulnérabilité et entraîne des conséquences | Voir la phrase type ci-dessous |

**Phrase type :** [une menace] exploite [une vulnérabilité] sur [un actif], ce qui entraîne [une conséquence pour l'activité].

# 3. Mesurer et décider

| Terme | En anglais | Définition | Exemple |
|---|---|---|---|
| Gravité | *Severity* | Importance des conséquences | G4 : la survie de l'activité est menacée |
| Vraisemblance | *Likelihood* | Possibilité que le scénario se réalise | V3 : réalisable avec des moyens courants |
| Risque inhérent, brut | *Inherent risk* | Niveau sans aucune mesure | Un accès ouvert à tous |
| Risque initial, actuel | *Current risk* | Niveau avec les mesures existantes | Un accès protégé par un mot de passe |
| Risque résiduel | *Residual risk* | Niveau après les mesures décidées | Un accès avec second facteur, des sauvegardes testées |
| Mesure de sécurité | *Control* | Ce qui modifie un risque : règle, organisation, technique | Double validation d'un virement |
| Propriétaire du risque | *Risk owner* | Personne qui a l'autorité pour décider du traitement et qui en répond | Le directeur des opérations |
| Appétit pour le risque | *Risk appetite* | Niveau et nature des risques que la direction accepte de prendre | « Aucun arrêt des expéditions de plus d'une journée » |

# 4. Nos propres termes

| Terme | Définition retenue dans l'organisation | Approuvée par, le |
|---|---|---|
| Incident majeur | [Par exemple : arrêt d'une activité essentielle de plus de quatre heures] | [ ] |
| Donnée sensible | [ ] | [ ] |
| Actif critique | [ ] | [ ] |
