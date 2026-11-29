[← 7. Tables de routage et routage statique](07-tables-de-routage.md) · [Sommaire](../README.md) · [9. NAT et translation d'adresses →](09-nat.md)

---

# 8. Routage dynamique : RIP, OSPF, BGP

## 8.1 IGP et EGP

Une route statique ne réagit pas à une panne. Un protocole dynamique fait échanger des informations entre routeurs, recalcule un chemin et met à jour la table de routage automatiquement.

```text
  AS 65010 (IGP : OSPF)                AS 65020 (IGP : EIGRP)
  R1 ─── R2 ─── R3 ─── eBGP/TCP179 ─── R4 ─── R5
        zone 0                              AS 100
```

L'**IGP** (*Interior Gateway Protocol*) opère dans un même système autonome ; l'**EGP** relie les systèmes autonomes, c'est le rôle de BGP sur Internet.

| Protocole | Famille | Métrique | Transport | Distance admin. |
|---|---|---|---|---|
| RIP v2 | Distance-vector | Nombre de sauts (max 15) | UDP/520 | 120 |
| EIGRP | Distance-vector avancé | Bande passante, délai, charge, fiabilité | IP proto 88 | 90 |
| OSPF | Link-state | Coût = 100 Mbps / bande passante | IP proto 89 | 110 |
| BGP | Path-vector | AS_PATH + politique | TCP/179 | 20 (eBGP), 200 (iBGP) |

## 8.2 Distance-vector et link-state

En **distance-vector** (RIP, EIGRP), chaque routeur annonce ses routes à ses voisins, qui ajoutent leur propre coût. RIP envoie sa table complète toutes les 30 s : convergence lente et risque de boucles, atténués par *split horizon*, *poison reverse* et *hold-down timers*. La métrique RIP est limitée à 15 sauts, 16 signifiant « inaccessible ».

EIGRP garde le principe mais calcule une métrique composée (bande passante + délai par défaut), converge vite avec l'algorithme DUAL et maintient des routes de secours (*feasible successors*) dans sa topologie.

En **link-state** (OSPF), chaque routeur décrit ses liens et inonde cette description dans sa zone. Chacun construit la même carte et calcule les plus courts chemins avec Dijkstra : convergence rapide, absence de boucles par construction, mais consommation mémoire/CPU et planification de zones obligatoire.

## 8.3 OSPF : voisinage, DR, zones et LSA

Le voisinage OSPF passe par `Down → Init → 2-Way → ExStart → Exchange → Loading → Full`. Les Hello utilisent `224.0.0.5`. Sur un segment Ethernet multi-accès, un **DR** et un **BDR** évitent les adjacences complètes : les autres routeurs (`DROTHER`) ne deviennent `Full` qu'avec eux via `224.0.0.6`.

- Élection du DR par priorité (`ip ospf priority`, 1 par défaut ; `0` = jamais DR) puis par Router ID le plus élevé. Un routeur ajouté après l'élection ne devient pas DR.
- Le **Router ID** est fixé par `router-id 1.1.1.1` sous le processus OSPF, sinon il est déduit de la plus haute adresse de loopback ou d'interface active.
- La zone `0` (backbone) est obligatoire. Un **ABR** relie une autre zone à la zone 0 et résume les préfixes (LSA de type 3). L'**ASBR** injecte des routes externes (LSA 5, ou 7 en zone NSSA).
- Le coût par défaut de `100 Mbps / bande passante` donne 1 pour du Fast Ethernet **et** du Gigabit Ethernet. Corrigez avec `auto-cost reference-bandwidth 10000` sur **tous** les routeurs de la zone.

| LSA | Émetteur | Contenu |
|---|---|---|
| 1 Router | Chaque routeur | Liens de la zone |
| 2 Network | DR | Routeurs du segment |
| 3 / 4 Summary | ABR | Préfixe d'une autre zone, chemin vers l'ASBR |
| 5 / 7 External | ASBR | Route extérieure, NSSA pour la type 7 |

## 8.4 BGP : AS et AS_PATH

BGP relie des systèmes autonomes. Les AS privés `64512–65534` servent en labo ; une session **eBGP** relie deux AS différents, une session **iBGP** deux routeurs du même AS. Les routes iBGP ne sont pas redistribuées entre pairs : il faut un maillage complet ou un *route reflector*.

```bash
router bgp 65010
 bgp router-id 1.1.1.1
 neighbor 203.0.113.2 remote-as 65020
 network 10.10.0.0 mask 255.255.0.0
```

`network` n'annonce un préfixe que s'il existe **exactement** dans la table de routage. `show ip bgp summary` doit afficher l'état `Established` ; `show ip bgp 10.10.0.0` montre l'`AS_PATH`. Un pair bloqué en `Active` signale souvent un TCP/179 filtré ou un AS distant erroné. ⚠️ Filtez toujours les annonces entrantes et sortantes avec des `route-map` ou `prefix-list`.

## 8.5 Commandes IOS de vérification

```bash
show ip protocols
show ip route
show ip ospf neighbor
show ip ospf database
show ip eigrp neighbors
show ip route ospf
```

`show ip protocols` est le point de départ : il indique les processus actifs, leurs réseaux annoncés, les distances administratives et les timers. `show ip ospf neighbor` doit afficher `FULL/DR`, `FULL/BDR` ou `FULL/DROTHER` : un voisin bloqué en `EXSTART` indique presque toujours une MTU différente de part et d'autre. `show ip ospf database` liste les LSA par type.

La commande `passive-interface` désactive les Hello sur une interface tout en continuant à annoncer son réseau : indispensable sur une interface LAN sans voisin OSPF.

```bash
router ospf 1
 router-id 1.1.1.1
 passive-interface default
 no passive-interface GigabitEthernet0/1
 network 172.16.1.0 0.0.0.3 area 0
 network 192.168.10.0 0.0.0.255 area 0
```

⚠️ Ne mettez jamais de processus OSPF ou EIGRP actif sur une interface face à Internet.

## 8.6 Convergence et choix de la route

La convergence comprend la **détection** (expiration du dead timer, 40 s par défaut en OSPF, ou BFD en moins d'une seconde), la **propagation** des mises à jour, puis le **calcul et l'installation** de la nouvelle route. Des timers agressifs (`ip ospf hello-interval 1`, `ip ospf dead-interval 4`) accélèrent la détection mais augmentent la charge et les risques de faux positifs.

Quand plusieurs protocoles annoncent le même préfixe, la distance administrative départage : connectée 0, statique 1, eBGP 20, EIGRP 90, OSPF 110, RIP 120, iBGP 200. `show ip route` affiche `[110/20]` (distance/métrique). La commande `distance` sous le processus permet de modifier ces valeurs, et une route statique flottante (chapitre 7) sert de secours.

## 8.7 Lab Packet Tracer — OSPF et serveur HTTP

**Topologie** : `R1` — `R2` — `R3` en chaîne sur les liens `172.16.12.0/30` et `172.16.23.0/30`. LAN de R1 : `192.168.10.0/24` avec `PC1`. LAN de R3 : `192.168.30.0/24` avec un **Packet Tracer Server** `SRV-WEB`. Tous les liens sont en `area 0`.

| Routeur | Liens | LAN | Router ID |
|---|---|---|---|
| `R1` | G0/0 `172.16.12.1/30` | G0/1 `192.168.10.1/24` | `1.1.1.1` |
| `R2` | G0/0 `172.16.12.2/30`, G0/1 `172.16.23.1/30` | — | `2.2.2.2` |
| `R3` | G0/0 `172.16.23.2/30` | G0/1 `192.168.30.1/24` | `3.3.3.3` |
| `SRV-WEB` | `192.168.30.80/24` | passerelle `192.168.30.1` | — |

**GUI du serveur** : cliquer `SRV-WEB` → `Desktop` → `IP Configuration` → `Static` et saisir `192.168.30.80`, masque `255.255.255.0`, passerelle `192.168.30.1`. Onglet `Services` → `HTTP` → `On` ; garder la page par défaut. Configurer `PC1` de la même façon avec `192.168.10.10/24`, passerelle `192.168.10.1`.

**IOS sur R1** (adapter les réseaux sur R2 et R3) :

```bash
enable
configure terminal
hostname R1
interface GigabitEthernet0/0
 ip address 172.16.12.1 255.255.255.252
 no shutdown
 exit
interface GigabitEthernet0/1
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
router ospf 1
 router-id 1.1.1.1
 passive-interface GigabitEthernet0/1
 network 172.16.12.0 0.0.0.3 area 0
 network 192.168.10.0 0.0.0.255 area 0
end
```

**Vérifications et résultats attendus** :

```bash
show ip ospf neighbor
show ip route ospf
show ip protocols
ping 192.168.30.80
traceroute 192.168.30.80
```

Sur R1, `show ip ospf neighbor` doit afficher `2.2.2.2 … FULL/BDR` via G0/0 ; `show ip route ospf` doit contenir `O 192.168.30.0/24 [110/…] via 172.16.12.2`. `traceroute` passe par `172.16.12.2` puis `172.16.23.2`. Depuis `PC1`, `Desktop → Web Browser` sur `http://192.168.30.80` affiche la page du serveur.

Pour comparer les protocoles, refaire le lab avec `router rip` puis `version 2` et `network 192.168.10.0` : `show ip protocols` indique alors RIP et `show ip route` affiche des routes `R [120/…]`. Variante EIGRP : `router eigrp 100` puis `network 192.168.10.0 0.0.0.255` ; `show ip eigrp neighbors` doit montrer les voisins `2.2.2.2` et `3.3.3.3`.

⚠️ Packet Tracer ne prend pas en charge toutes les sous-commandes BGP IOS : pour le lab BGP, limitez-vous à `router bgp`, `neighbor … remote-as` et `network`, puis vérifiez avec `show ip bgp summary`. Sauvegardez le `.pkt` et les `running-config`.

---

[← 7. Tables de routage et routage statique](07-tables-de-routage.md) · [Sommaire](../README.md) · [9. NAT et translation d'adresses →](09-nat.md)
