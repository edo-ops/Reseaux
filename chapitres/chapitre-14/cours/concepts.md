# 14. Concepts : OSPF mono-zone

## 14.1 Un protocole à état de lien

OSPF ( Open Shortest Path First ) utilise l'algorithme de Dijkstra. Chaque routeur décrit ses interfaces (réseau, masque, coût, voisins) dans des **LSA** (Link-State Advertisements), inonde ces LSA dans sa zone et construit une identique **LSDB** (Link-State Database). Il calcule ensuite l'arbre de plus court chemin vers tous les réseaux.

| Caractéristique | Valeur ou comportement |
| --- | --- |
| Algorithme | Dijkstra / SPF, état de lien |
| AD par défaut | 110 |
| Multicast | 224.0.0.5 (tous les routeurs OSPF), 224.0.0.6 (DR et BDR) |
| Hello / Dead | 10 s / 40 s sur un segment broadcast |
| Métrique | Coût cumulé, `coût = 10^8 / bande passante en bit/s` |
| Zone | Identifiant 0 ou 0.0.0.0 pour le backbone |

⚠️ Contrairement à RIP, OSPF ne transmet pas sa table de routage : il transmet des descriptions de liens. Deux routeurs peuvent donc calculer des chemins différents à partir de la même LSDB locale.

## 14.2 Router-id et identité

Le **router-id** est une adresse IPv4 de 32 bits qui identifie le routeur dans la zone. Il est élu selon l'ordre : router-id configuré manuellement, puis adresse IP la plus haute d'une interface loopback active, puis adresse IP la plus haute d'une interface physique active.

| Méthode | Stabilité |
| --- | --- |
| `router-id 1.1.1.1` | Maximale, recommandée en production |
| Loopback la plus haute | Bonne, car l'interface ne tombe pas |
| Interface physique la plus haute | Fragile : un changement d'adresse change l'identité |

⚠️ Le router-id n'est pas une adresse IP joignable obligatoirement, mais il doit être unique dans la zone. Après un changement, utiliser `clear ip ospf process` pour qu'il soit pris en compte.

## 14.3 Formation du voisinage

| État | Signification |
| --- | --- |
| Down | Aucun hello reçu |
| Init | Hello reçu, mais le routeur ne s'y voit pas encore |
| 2-Way | Voisinage bidirectionnel établi ; élection DR/BDR |
| ExStart | Négociation du maître et de la séquence DBD |
| Exchange | Échange des Database Description packets |
| Loading | Demande de LSA manquantes (LSR/LSU) |
| Full | LSDB synchronisée, adjacency complète |

Sur un lien point-à-point, l'adjacence se forme directement entre les deux routeurs. Sur un segment broadcast, seuls le DR et le BDR établissent des adjacences complètes avec les autres routeurs (DROthers restent en 2-Way entre eux).

## 14.4 DR et BDR

Le **Designated Router** réduit le nombre d'adjacences de N×(N-1)/2 à 2×(N-2)+1 sur un segment multiaccès. Le BDR prend le relais en cas de défaillance du DR.

| Règle | Détail |
| --- | --- |
| Élection | Priorité la plus haute, puis router-id le plus haut |
| Priorité par défaut | 1 ; `ip ospf priority 0` interdit toute participation |
| Non-préemptif | Un DR élu n'est pas remplacé par un routeur plus prioritaire arrivé plus tard |
| Adresses multicast | Hello vers 224.0.0.5, LSA vers le DR sur 224.0.0.6 |

⚠️ Le DR n'est pas élu sur les liaisons point-à-point OSPF de type point-to-point. Dans le TP, les liens Ethernet /30 sont des segments broadcast : l'élection a donc bien lieu et les priorités sont fixées volontairement.

## 14.5 LSA et calcul de route

| Type de LSA | Nom | Contenu dans une zone unique |
| --- | --- | --- |
| Type 1 | Router LSA | Liens et coûts de chaque routeur de la zone |
| Type 2 | Network LSA | Réseau broadcast et routeurs attachés, généré par le DR |
| Type 3 | Summary LSA | Routes vers d'autres zones, absent en mono-zone |

Le coût d'une interface FastEthernet (100 Mbit/s) vaut 1, celui d'un GigabitEthernet vaut 1 également dans l'implémentation Cisco par défaut (coût de référence 100 Mbit/s), tandis qu'une liaison 64 kbit/s coûte 1562. Le chemin retenu minimise la somme des coûts de sortie.

⚠️ En mono-zone, tous les routeurs doivent partager exactement la même LSDB. Une zone mal configurée (`area 0` sur l'un, `area 10` sur l'autre) empêche l'adjacence.
