# Méthodologie de dépannage et documentation réseau — Concepts

## 1. Une démarche en six étapes

Le dépannage efficace ne consiste pas à essayer des commandes au hasard : il suit un chemin décisionnel qui réduit progressivement le nombre de causes possibles.

| Étape | Question posée | Commandes ou livrables typiques |
|---|---|---|
| 1. Délimiter | Qui est touché, depuis quand, sur quel service ? | journal d'incident, `show clock` |
| 2. Observer couche 1/2 | Le lien est-il actif, le VLAN est-il présent ? | `show ip interface brief`, `show vlan brief` |
| 3. Vérifier couche 3 | L'adresse, le masque, la passerelle et la route sont-ils bons ? | `show ip route`, `ping` |
| 4. Tester les services | DNS, HTTP, SSH répondent-ils ? | `traceroute`, tests applicatifs |
| 5. Contrôler la sécurité | Une ACL ou un pare-feu bloque-t-il ? | `show access-lists`, `show logging` |
| 6. Corriger une variable | Quelle modification unique explique le retour à la normale ? | `configure terminal`, `copy running-config startup-config` |

⚠️ Changer plusieurs paramètres à la fois rend impossible l'identification de la cause racine : on corrige une variable, on teste, puis on recommence si besoin.

## 2. Délimiter le périmètre

Un bon journal d'incident consigne : date et heure, identifiant de l'équipement, service touché, utilisateurs affectés, symptôme exact, messages d'erreur, commandes exécutées et résultats. Cette traçabilité évite de refaire les mêmes tests et facilite la remontée vers le support.

Les livrables documentaires sont le **journal d'incident**, le **plan d'adressage** et le **diagramme de topologie**. Sans eux, une panne de trunk peut être confondue avec une panne de route pendant plusieurs heures.

## 3. Couche 1 et couche 2 avant couche 3

Un `ping` qui échoue n'est pas forcément un problème de routage. Avant d'inspecter la table de routage, vérifier l'état physique (`up/up` ou `down/down`), les erreurs d'interface (`CRC`, collisions, `input errors`), l'appartenance au VLAN et la liste des VLAN autorisés sur le trunk.

| Symptôme | Couche suspectée | Vérification IOS |
|---|---|---|
| `down/down` | couche 1, câble ou port | `show interfaces g0/1` |
| `up/down` | protocole, duplex, trunk | `show interfaces trunk` |
| VLAN absent | couche 2 | `show vlan brief` |
| `up/up` mais pas de ping | couche 3 ou ACL | `show ip route`, `show access-lists` |

⚠️ Un trunk peut être `up/up` alors qu'un VLAN n'y est pas autorisé : l'état du lien ne prouve pas la présence du trafic attendu.

## 4. Couche 3 et services

`ping` teste la joignabilité ; `traceroute` montre le chemin et localise le saut où le trafic s'arrête. `show ip route` doit contenir une route vers le réseau distant, appris par une route connectée, statique ou un protocole dynamique. Une passerelle mal saisie sur un hôte produit un symptôme identique à une route manquante sur le routeur.

## 5. Sécurité et `debug`

Une ACL peut laisser passer le `ping` mais bloquer TCP/22 ou TCP/80. `show access-lists` affiche les compteurs de correspondance : des compteurs qui restent à zéro indiquent une ACL non appliquée ou un trafic ne correspondant pas à la ligne.

⚠️ `debug` consomme CPU et peut noyer la console. Le limiter avec une ACL de debug (`debug ip packet 100`), le désactiver avec `no debug all` ou `undebug all`, et ne l'activer que sur un trafic ciblé.
