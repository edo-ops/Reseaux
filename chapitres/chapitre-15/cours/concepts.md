# 15. Concepts : OSPF multi-zones et redistribution

## 15.1 Pourquoi découper OSPF en zones

Une zone limite la taille de la LSDB et la portée des inondations LSA. Le calcul SPF reste local à une zone, ce qui réduit la charge CPU et la quantité d'informations échangées. Le découpage doit être hiérarchique : **toutes les zones non backbone se raccordent à l'area 0**.

| Rôle | Définition | Équipement du TP |
| --- | --- | --- |
| Backbone | Area 0, cœur de l'architecture | R1 et R2 |
| Routeur interne | Toutes ses interfaces sont dans la même zone | R1 (area 0), R3 (area 10) |
| ABR | Area Border Router, interface dans area 0 et dans une autre zone | R2 |
| ASBR | Autonomous System Boundary Router, redistribue des routes externes | R2 |

⚠️ Deux zones non backbone ne peuvent pas échanger de routes directement : le trafic inter-zones passe toujours par l'area 0. Une liaison virtuelle peut dépanner une zone non connectée au backbone, mais Packet Tracer ne la prend pas en charge.

## 15.2 Types de LSA et routes

| Type de LSA | Producteur | Portée | Rôle |
| --- | --- | --- | --- |
| 1 Router | Chaque routeur | Zone locale | Liens, voisins et coûts |
| 2 Network | DR | Zone locale | Réseau broadcast et routeurs attachés |
| 3 Summary | ABR | Zones voisines | Préfixe inter-zones |
| 4 ASBR Summary | ABR | Zones hors celle de l'ASBR | Chemin vers l'ASBR |
| 5 External | ASBR | Domaine OSPF hors zone stub | Route redistribuée |

| Code dans `show ip route` | Signification | AD |
| --- | --- | --- |
| `O` | Route intra-zone | 110 |
| `O IA` | Route inter-zones (Inter-Area) | 110 |
| `O E1` | Route externe, coût = externe + interne | 110 |
| `O E2` | Route externe, coût externe constant (défaut 20) | 110 |
| `O*E2` | Route par défaut externe | 110 |

⚠️ L'AD est identique pour tous les types OSPF : ce sont les codes et la portée des LSA qui permettent de distinguer l'origine d'une route.

## 15.3 Récapitulation inter-zones

L'ABR récapitule les réseaux d'une zone avant de les annoncer dans une autre avec `area range`. Dans le TP, les réseaux 192.168.30.0/24 et 192.168.31.0/24 de l'area 10 sont agrégés en **192.168.30.0/23** vers l'area 0.

| sans résumé | avec `area range 192.168.30.0 255.255.254.0` |
| --- | --- |
| Deux LSA type 3 vers l'area 0 | Une seule LSA type 3 vers l'area 0 |
| LSDB plus grande | LSDB réduite |
| Changement propagé dans toute l'area 0 | Changement masqué si le résumé reste valide |

⚠️ La récapitulation s'applique uniquement sur l'ABR et uniquement aux routes **intra-zone** de la zone source. Elle ne réduit pas les LSA internes à l'area 10.

## 15.4 Redistribution et route par défaut

La redistribution injecte dans OSPF des routes apprises par une autre source : statique, RIP, EIGRP, BGP ou connectée. `redistribute static subnets` n'importe que les routes statiques à masque explicite ; sans le mot-clé `subnets`, seules les routes classful sont importées.

| Méthode | Commande | Conséquence |
| --- | --- | --- |
| Routes statiques | `redistribute static subnets` | LSA type 5, code `O E2` |
| Route par défaut | `default-information originate` | LSA type 5 pour 0.0.0.0/0, code `O*E2` |
| Métrique | `metric 50` | Remplace la métrique externe 20 |
| Type | `metric-type 1` | Additionne le coût interne au coût externe |

⚠️ `default-information originate` n'émet rien si aucune route par défaut n'existe dans la table, sauf avec l'option `always`. La route redistribuée doit elle-même être valide : une statique vers une interface down n'est pas installée.

## 15.5 Limitations propres à Packet Tracer

| Commande ou fonction | Comportement dans Packet Tracer |
| --- | --- |
| `area range` | Souvent acceptée mais non récapitulée dans la table : vérifier la topologie simulée |
| `show ip ospf border-routers` | Fréquemment absente ; repli sur `show ip ospf database summary` et `show ip route` |
| `show ip ospf database external` | Sortie simplifiée ou vide selon la version |
| `default-information originate` | Support partiel ; ajouter `always` si nécessaire |
| Virtual link | Non prise en charge |
| LSA type 4 et 5 détaillées | Affichage limité, parfois regroupé |

⚠️ Ces limites sont propres au simulateur, pas à Cisco IOS réel. Pour valider un TP dans Packet Tracer, privilégier `show ip ospf neighbor`, `show ip route` et `ping` ; expliquer les différences observées dans le compte rendu.
