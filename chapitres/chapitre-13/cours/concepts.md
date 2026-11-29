# 13. Concepts : RIP et EIGRP

## 13.1 Routage dynamique et vecteur distance

Un protocole de routage dynamique permet aux routeurs d'échanger automatiquement les réseaux qu'ils connaissent. Un algorithme à **vecteur distance** (Bellman-Ford) raisonne ainsi : « je peux atteindre le réseau X par le voisin V, à une distance D ». Chaque routeur transmet à ses voisins sa table de routage, puis choisit le meilleur chemin selon sa propre métrique.

| Protocole | Famille | Métrique | AD interne | AD externe | Update |
| --- | --- | --- | --- | --- | --- |
| RIP v2 | Vecteur distance | Nombre de sauts, max 15 | 120 | 120 | 30 s, broadcast 255.255.255.255 |
| EIGRP | Vecteur distance avancé (DUAL) | Bande passante + délai | 90 | 170 | Déclenché, multicast 224.0.0.10 |

⚠️ Une métrique **différente** entre deux protocoles n'est pas comparable : IOS compare d'abord l'AD (administrative distance), puis la métrique à l'intérieur d'un même protocole.

## 13.2 RIP : sauts, timers et version 2

RIP compte le nombre de routeurs traversés. Une route à 16 sauts est considerée inaccessible. Les timers par défaut sont :

| Timer | Valeur | Rôle |
| --- | --- | --- |
| Update | 30 s | Périodicité d'envoi de la table |
| Invalid | 180 s | Route marquée possiblement down |
| Holddown | 180 s | Période d'ignorance d'une info moins bonne |
| Flush | 240 s | Suppression définitive de la route |

RIP version 1 envoie des mises à jour classful sans masque. RIP **version 2** transporte le masque, utilise le multicast 224.0.0.9 et prend en charge l'authentification. La commande `no auto-summary` désactive la récapitulation automatique au frontière de classe, indispensable avec des sous-réseaux /24 et /30.

⚠️ Sans `version 2` et `no auto-summary`, les réseaux 10.0.12.0/30 et 10.0.23.0/30 sont annoncés comme un unique 10.0.0.0/8 : le TP échoue.

## 13.3 Boucles et mécanismes de protection

| Mécanisme | Principe |
| --- | --- |
| Split horizon | Ne pas renvoyer une route vers l'interface par laquelle elle a été apprise |
| Poison reverse | Renvoyer la route avec métrique 16 (infinie) pour prévenir le voisin |
| Triggered update | Envoyer immédiatement une mise à jour lors d'un changement |
| Holddown timer | Ignorer temporairement une route de métrique dégradée |
| Count to infinity | Limitation par 16 sauts, qui reste le défaut de RIP |

## 13.4 EIGRP et DUAL

EIGRP utilise l'algorithme DUAL (Diffusing Update ALgorithm). Il calcule une **successeur** (meilleure route) et des **feasible successors** (routes de secours garanties sans boucle). La condition de faisabilité : la distance annoncée par un voisin doit être strictement inférieure à la distance viable locale.

La métrique par défaut combine bande passante minimale et délai cumulé :
`métrique = 256 × ((10^7 / BW_min en kbit/s) + (somme des délais en dixièmes de ms))`.

| Élément | Valeur ou rôle |
| --- | --- |
| Hello | 5 s sur LAN et liaisons point-à-point rapides, 60 s sur liaisons lentes |
| Hold time | 15 s (ou 180 s sur liaison lente) |
| Voisinage | Table `show ip eigrp neighbors` |
| Topologie | Table `show ip eigrp topology`, successeur précédé de `P` |
| Numéro d'AS | Identique sur tous les routeurs d'un domaine EIGRP (100 dans ce chapitre) |

⚠️ EIGRP n'est pas un protocole ouvert propriétaire Cisco depuis 2013 (RFC 7868), mais Packet Tracer n'implémente qu'un sous-ensemble des fonctions : pas de named mode, pas de stub complet, pas de variance avancée.

## 13.5 Choisir entre RIP et EIGRP

| Critère | RIP v2 | EIGRP |
| --- | --- | --- |
| Convergence | Lente, 30 s à plusieurs minutes | Rapide, souvent < 1 s avec successeur de secours |
| Métrique | Sauts uniquement | Bande passante, délai, charge, fiabilité, MTU |
| Charge CPU et mémoire | Faible | Modérée |
| Cas d'usage | Petits réseaux pédagogiques | Réseaux campus et WAN Cisco |

⚠️ Dans un réseau de production actuel, on privilégie plutôt OSPF ou IS-IS ; RIP et EIGRP restent essentiels pour comprendre les algorithmes et réussir les certifications Cisco.
