---
ref: GOUV-10-03-02
titre: Installer les correctifs, dans le bon ordre
validation: lu
clauses: ["ISO 27001 A.8.8", "NIS2 art. 21"]
---

L'outil d'analyse de la PME affiche 1 240 vulnérabilités. Le technicien commence par la première de la liste. Trois semaines plus tard, il en a corrigé 200, sur des postes de bureau. L'application d'expédition, accessible aux clients depuis Internet, attend toujours.

Une **vulnérabilité** est une faiblesse que l'on peut exploiter. Un **correctif** (*patch*) la répare. Il en sort chaque jour, et aucune équipe ne les installe tous immédiatement. Il faut choisir.

## Trois questions pour trier

1. **La faille est-elle déjà exploitée ?** Le CERT-FR publie des alertes, et l'agence américaine CISA tient une liste des vulnérabilités exploitées.
2. **Le système est-il exposé ?** Un serveur ouvert sur Internet passe avant un poste isolé.
3. **Qu'est-ce qui s'arrête s'il est attaqué ?** L'inventaire de GOUV-06 le dit.

Chaque vulnérabilité publiée reçoit souvent une note de gravité technique de 0 à 10, le **CVSS**. Elle est calculée sans connaître votre entreprise. Une note de 9,8 sur un appareil débranché peut attendre ; une note de 7,5 sur le portail des clients, déjà exploitée ailleurs, demande une action aujourd'hui.

## Des délais que l'on peut tenir

| Situation | Délai fixé par la PME |
|---|---|
| Faille exploitée, système exposé | 48 heures |
| Faille grave, système exposé ou essentiel | 14 jours |
| Autres failles graves | 30 jours |
| Le reste | Prochaine mise à jour groupée, chaque trimestre |

Ces délais appartiennent à l'entreprise. Vérifiez toutefois vos obligations : la norme PCI DSS, par exemple, impose un mois pour les correctifs critiques. Un délai de 24 heures écrit dans la politique et jamais respecté serait un écart à chaque audit.

## Tester sans traîner

Un correctif peut casser une application. On l'essaie donc sur un système de test, ou sur trois postes volontaires, avant de l'étendre. Il suit le circuit des changements : standard pour les postes, normal pour les serveurs, urgent si la faille est exploitée.

:::exemple L'application d'expédition
L'éditeur annonce une faille exploitée un mercredi soir. Jeudi matin, la DSI ferme l'accès depuis Internet, en gardant le réseau interne. Les clients appellent, une page les informe. Le correctif est testé l'après-midi, installé à 20 heures, et l'accès rouvert vendredi à 7 heures. Le changement est documenté le même jour.
:::

L'équipe a gagné du temps en réduisant l'exposition, avant même d'avoir le correctif.

## Quand il n'y a pas de correctif

Désactivez la fonction concernée, limitez les accès, surveillez de plus près. Si la situation dure, passez par une mesure compensatoire (GOUV-09).

## Vérifier que c'est fait

« Déployé » dans l'outil ne veut pas dire « installé ». Relancez l'analyse après coup. Comptez aussi les machines que l'outil ne voit plus : ce sont souvent les plus en retard.

:::retenir
Corrigez d'abord les failles exploitées, puis les systèmes exposés ou essentiels. Fixez des délais réalistes, testez brièvement, réduisez l'exposition en attendant et vérifiez par une nouvelle analyse.
:::
