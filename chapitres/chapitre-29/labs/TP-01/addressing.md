# 29 — TP-01 : plan d'adressage complet

## 1. Réseaux

| Réseau \| masque | Usage | Passerelle \| remark |
|---|---|---|
| `192.168.10.0/24` \| `255.255.255.0` | LAN site A | `192.168.10.254` (HSRP) |
| `192.168.20.0/24` \| `255.255.255.0` | LAN site B | `192.168.20.1` (R-B1) |
| `172.16.1.0/30` | WAN R-A1 à R-ISP | `.1` R-A1, `.2` R-ISP |
| `172.16.2.0/30` | WAN R-A2 à R-ISP | `.1` R-A2, `.2` R-ISP |
| `172.16.3.0/30` | WAN R-B1 à R-ISP | `.1` R-B1, `.2` R-ISP |
| `192.168.100.0/30` | Tunnel primaire A1 à B1 | `.1` R-A1, `.2` R-B1 |
| `192.168.100.4/30` | Tunnel secours A2 à B1 | `.5` R-A2, `.6` R-B1 |
| `10.0.0.0/24` réservé | Loopbacks `/32` annoncées en OSPF | — |
| `203.0.113.1/32` | Internet simulé sur R-ISP Loopback1 | — |

## 2. Loopbacks et identifiants OSPF

| Routeur | Loopback0 | Router-id | Rôle dans le tunnel |
|---|---|---|---|
| `R-A1` | `10.0.0.1/32` | `10.0.0.1` | Source du tunnel primaire, peer de R-B1 |
| `R-A2` | `10.0.0.2/32` | `10.0.0.2` | Source du tunnel de secours |
| `R-B1` | `10.0.0.3/32` | `10.0.0.3` | Destination des deux tunnels |
| `R-ISP` | `10.0.0.9/32` | `10.0.0.9` | Serveur NTP, stabilité OSPF |

## 3. Adresses des postes et services

| Équipement | Adresse \| masque | Passerelle | Service |
|---|---|---|---|
| `PC-A` | `192.168.10.10/24` | `192.168.10.254` | Ping inter-sites et test PAT |
| `R-A1 Gi0/0` | `192.168.10.1/24` | — | HSRP actif, NAT inside |
| `R-A2 Gi0/0` | `192.168.10.2/24` | — | HSRP standby, NAT inside |
| `R-B1 Gi0/0` | `192.168.20.1/24` | — | NAT inside, supervision |
| `PC-B` | `192.168.20.10/24` | `192.168.20.1` | Cible du ping inter-sites |
| `Serveur-Sup` | `192.168.20.50/24` | `192.168.20.1` | Syslog, SNMP, NTP client |

IP HSRP virtuelle : `192.168.10.254`, groupe 10, version 2. R-A1 a une priorité de 110 avec tracking de `Gi0/1` (malus 30), R-A2 une priorité de 100. Les deux routeurs ont `preempt`.

## 4. Routes statiques via tunnel

| Routeur | Destination | Next-hop | Distance administrative |
|---|---|---|---|
| `R-A1` | `192.168.20.0/24` | `192.168.100.2` | 1 (par défaut) |
| `R-A2` | `192.168.20.0/24` | `192.168.100.6` | 1 (par défaut) |
| `R-B1` | `192.168.10.0/24` | `192.168.100.1` | 10 (chemin principal) |
| `R-B1` | `192.168.10.0/24` | `192.168.100.5` | 200 (chemin de secours) |

La route de secours n'est installée que si le tunnel primaire devient indisponible : c'est une *floating static route*.

## 5. Paramètres de chiffrement et de NAT

| Paramètre | Valeur |
|---|---|
| Liste d'intérêt R-A1 | `access-list 110 permit gre host 10.0.0.1 host 10.0.0.3` |
| Liste d'intérêt R-A2 | `access-list 110 permit gre host 10.0.0.2 host 10.0.0.3` |
| Liste d'intérêt R-B1 | `access-list 110` vers `10.0.0.1`, `access-list 111` vers `10.0.0.2` |
| IKE policy | `encr aes`, `hash sha`, `authentication pre-share`, `group 2`, `lifetime 86400` |
| Clé pré-partagée | `CISCO123` (identique sur les peers) |
| Transform-set | `TS-AES-SHA` avec `esp-aes esp-sha-hmac` |
| Crypto map | `CMAP-A` sur R-A1/R-A2, `CMAP-B` sur R-B1, appliquée à `Gi0/1` |
| Exemption NAT | ACL `111` inter-sites en `route-map deny 10`, ACL `112 any` en `permit 20` |
| PAT | `ip nat inside source route-map NAT-EXEMPT interface Gi0/1 overload` |
| Supervision | `ntp server 10.0.0.9`, `logging host 192.168.20.50`, `snmp-server community RO-SNMP RO` |

⚠️ Les listes `111` et `112` utilisées pour la route-map sur R-A1/R-A2 sont locales à chaque routeur : sur R-B1, la liste 111 sert à la crypto. Ne pas recopier aveuglément les numéros d'ACL d'un routeur à l'autre sans vérifier leur contenu.
