---
ref: GOUV-05-01-01
titre: Pourquoi une politique de sécurité ?
validation: lu
clauses: ["ISO 27001 §5.2"]
---

Une direction ne peut pas trancher elle-même chaque question de sécurité. Faut-il autoriser l'accès à la messagerie depuis un téléphone personnel ? Un prestataire peut-il travailler sur un poste qui n'appartient pas à l'entreprise ? Combien de temps garder les journaux de connexion ? Sans cadre écrit, chaque réponse dépend de la personne qui la donne, et deux services voisins finissent par appliquer des règles contraires.

La politique de sécurité règle ce problème une fois pour toutes. La direction y fixe ses intentions et ses exigences ; les équipes les appliquent ensuite dans leurs décisions du quotidien, sans remonter chaque question. C'est le premier document de la sécurité et celui dont dépendent tous les autres.

En France, on parle souvent de **PSSI**, pour politique de sécurité des systèmes d'information. Les normes ISO emploient « politique de sécurité de l'information », une formule plus large : l'information à protéger se trouve aussi sur papier, dans les échanges oraux et dans la tête des salariés. Ce module utilise ce second terme, mais les deux désignent le même document dans la plupart des organisations.

## Le quoi et le pourquoi

Une politique dit **ce que l'organisation veut obtenir et pourquoi**. Elle ne dit pas comment s'y prendre techniquement. Comparez ces deux phrases :

> Les données des clients ne sont accessibles qu'aux personnes qui en ont besoin pour leur mission, y compris lorsqu'elles travaillent hors des locaux.

> Les postes nomades utilisent un VPN IPsec et un chiffrement de disque BitLocker.

La première a sa place dans une politique : elle dit qui doit pouvoir accéder, on peut vérifier qu'elle est respectée, et elle restera juste dans cinq ans, quel que soit l'outil choisi d'ici là. La seconde est une décision technique : elle changera au prochain renouvellement du parc et relève d'un document de niveau inférieur, que le chapitre suivant présente.

Cette distinction protège la politique. Un texte qui mélange intentions et réglages doit être réécrit et réapprouvé à chaque évolution technique ; la direction finit par ne plus le relire, et il perd sa valeur d'engagement.

## Ce que la politique apporte

Une politique approuvée sert d'abord à **arbitrer**. Quand un projet métier demande une dérogation ou qu'un service conteste une mesure, la discussion part d'un texte que la direction a signé, et non de l'avis du responsable sécurité.

Elle rend aussi la sécurité **cohérente** : le même niveau d'exigence s'applique au siège, dans les agences et chez les prestataires.

Enfin, elle **sert de preuve**. Un auditeur de certification, un régulateur ou un grand client commence presque toujours par demander la politique de sécurité et la date de sa dernière approbation. Son absence, ou une version de 2019 jamais revue, est souvent la première non-conformité relevée.

:::a-faire Exemple vécu
Ajouter une situation réelle (anonymisée) où l'absence de politique écrite a bloqué ou faussé une décision : par exemple un projet retardé faute de règle sur le cloud, ou deux filiales aux règles contradictoires.
:::

:::retenir
La politique est la voix de la direction sur la sécurité. Elle fixe le quoi et le pourquoi, reste stable dans le temps, et laisse le comment aux documents qui en découlent.
:::
