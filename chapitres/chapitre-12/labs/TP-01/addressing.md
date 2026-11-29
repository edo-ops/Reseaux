# Plan d'adressage — TP-01 Routage statique

## Réseaux

| Réseau | Masque | Usage |
|---|---|---|
| `192.168.10.0` | `255.255.255.0` | LAN de R1, PC1 |
| `192.168.20.0` | `255.255.255.0` | LAN de R2, PC2 |
| `192.168.30.0` | `255.255.255.0` | LAN de R3, PC3 |
| `10.0.12.0` | `255.255.255.252` | Lien R1—R2 (/30) |
| `10.0.23.0` | `255.255.255.252` | Lien R2—R3 (/30) |

## Interfaces des routeurs

| Routeur | Interface | Adresse IP | Masque | Réseau connecté |
|---|---|---|---|---|
| R1 | `GigabitEthernet0/0` | `192.168.10.1` | `255.255.255.0` | LAN 10 |
| R1 | `GigabitEthernet0/1` | `10.0.12.1` | `255.255.255.252` | Lien R1—R2 |
| R2 | `GigabitEthernet0/0` | `10.0.12.2` | `255.255.255.252` | Lien R1—R2 |
| R2 | `GigabitEthernet0/1` | `10.0.23.1` | `255.255.255.252` | Lien R2—R3 |
| R2 | `GigabitEthernet0/2` | `192.168.20.1` | `255.255.255.0` | LAN 20 |
| R3 | `GigabitEthernet0/0` | `10.0.23.2` | `255.255.255.252` | Lien R2—R3 |
| R3 | `GigabitEthernet0/1` | `192.168.30.1` | `255.255.255.0` | LAN 30 |

## Postes

| Poste | Adresse IP | Masque | Passerelle par défaut |
|---|---|---|---|
| PC1 | `192.168.10.10` | `255.255.255.0` | `192.168.10.1` |
| PC2 | `192.168.20.10` | `255.255.255.0` | `192.168.20.1` |
| PC3 | `192.168.30.10` | `255.255.255.0` | `192.168.30.1` |

## Table statique attendue

| Routeur | Commande IOS | Route installée |
|---|---|---|
| R1 | `ip route 192.168.20.0 255.255.255.0 10.0.12.2` | `S [1/0] via 10.0.12.2` |
| R1 | `ip route 192.168.30.0 255.255.255.0 10.0.12.2` | `S [1/0] via 10.0.12.2` |
| R2 | `ip route 192.168.10.0 255.255.255.0 10.0.12.1` | `S [1/0] via 10.0.12.1` |
| R2 | `ip route 192.168.30.0 255.255.255.0 10.0.23.2` | `S [1/0] via 10.0.23.2` |
| R3 | `ip route 0.0.0.0 0.0.0.0 10.0.23.1` | `S* [1/0] via 10.0.23.1` |

⚠️ Chaque next-hop doit appartenir à un réseau directement connecté au routeur qui porte la route.
