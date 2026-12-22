---
ref: NP-POL-05
type: Plan · Incidents
titre: Plan de réponse aux incidents
version: 1.0
module: GOUV-16
references: ISO 27001 A.5.24 à A.5.28 · NIS2 art. 21 et 23
---

> Modèle NormaPrep. Gardez ce plan court et imprimez-le en [trois] exemplaires. Vérifiez les contacts chaque trimestre et faites-le approuver par la direction.

# 1. Les niveaux

| Niveau | Critères | Dirige | Direction |
|---|---|---|---|
| Mineur | Une personne ou un poste, sans effet sur l'activité | [Informatique] | Informée dans le tableau de bord |
| Sérieux | Un service gêné, ou des informations internes peut-être lues | [RSSI] | Prévenue le jour même |
| Majeur | [Activité essentielle] arrêtée, données de clients sorties, attaque qui s'étend | [Directeur général] | Appelée sous [30 minutes] |

Dans le doute, retenir le niveau le plus élevé. Un appel inutile n'est jamais reproché.

# 2. Les contacts

| Rôle | Fonction, téléphone personnel | Remplaçant, téléphone |
|---|---|---|
| Pilote | [ ] | [ ] |
| Équipe technique | [ ] | [ ] |
| Secrétaire (main courante) | [ ] | [ ] |
| Juridique et délais | [ ] | [ ] |
| Communication | [ ] | [ ] |
| Métiers | [ ] | [ ] |
| Direction | [ ] | [ ] |

Sans réponse au bout de [dix minutes], appeler le remplaçant. Canal de secours, hors du réseau : [application, groupe].

| Extérieur | Numéro, référence du contrat |
|---|---|
| Prestataire de réponse à incident | [ ] |
| Surveillance, hébergeur, opérateur | [ ] |
| Assureur | [Police n°, numéro d'urgence] |
| Police ou gendarmerie, 17Cyber | [ ] |
| Autorité à prévenir | [Portail, identifiant] |

# 3. Les pouvoirs

| Décision | Peut la prendre seul | Prévient ensuite |
|---|---|---|
| Isoler un poste, suspendre un compte | [Technicien d'astreinte] | [RSSI] |
| Isoler un serveur essentiel, attaque en cours | [Technicien d'astreinte] | [RSSI, métier concerné] |
| Couper Internet ou un site | [DSI ou RSSI] | [Directeur général] |
| Arrêter une activité | [Directeur des opérations] | [Directeur général] |
| Parler à la presse, répondre à l'attaquant | [Directeur général] seulement | |

# 4. Les premières actions

1. Vérifier que personne n'est en danger.
2. Isoler les machines touchées du réseau, sans les éteindre.
3. Ouvrir la main courante : heure, fait, décision, fonction.
4. Donner un niveau, appeler, fixer l'heure du premier point.
5. Conserver les journaux et une copie avant toute réinstallation.
6. Lancer le travail sans l'outil : [procédure papier, lieu de rangement].

# 5. Les délais

Point de départ : l'heure à laquelle l'importance de l'incident est comprise. La noter.

| Vers qui | Délai | Chargé de l'envoi |
|---|---|---|
| [Client, contrat] | [ ] heures | [ ] |
| Autorité, alerte précoce (NIS2) | 24 heures | [ ] |
| Autorité, notification (NIS2) | 72 heures | [ ] |
| Plainte, pour l'indemnisation | 72 heures, à vérifier | [Personne habilitée] |
| Assureur | [Voir contrat] | [ ] |
| Données personnelles | [Voir délégué à la protection des données] | [ ] |
| Autorité, rapport final (NIS2) | Un mois après la notification | [ ] |

# 6. Le message type

« [Fait, en une phrase.] Pour vous, cela signifie [effet]. Nous [action en cours]. Nous ignorons encore [point]. Nous vous conseillons de [geste]. Prochaine information à [heure]. »

# 7. Redémarrer

- [ ] L'entrée de l'attaquant est connue et fermée, ou la reprise est isolée et surveillée.
- [ ] Les comptes utilisés sont suspendus, les mots de passe concernés changés.
- [ ] La copie restaurée date d'avant l'intrusion et a été contrôlée.
- [ ] Une surveillance renforcée est en place jusqu'au [date].
- [ ] Le métier a vérifié ses données.

Clôture décidée par [fonction]. Retour d'expérience dans les [quinze jours].

# 8. Approbation

| Approuvé par (fonction) | Date | Prochaine révision | Dernier exercice |
|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] |
