# TP-01 — Topologie

## Schéma Packet Tracer

```mermaid
graph LR
    PC1["PC1 - PC-PT - Fa0 - 192.168.10.10/24 - DG 192.168.10.1"]
    SW1["SW1 - 2960 - Fa0/1 et Fa0/2 - Vlan1 192.168.10.2/24"]
    R1["R1 - 1941 - G0/0 192.168.10.1/24 - G0/1 192.168.20.1/24"]
    PC2["PC2 - PC-PT - Fa0 - 192.168.20.10/24 - DG 192.168.20.1"]
    PC1 -->|"Copper Straight-Through"| SW1
    SW1 -->|"Copper Straight-Through"| R1
    R1 -->|"Copper Straight-Through"| PC2
```

*Légende : les flèches indiquent les liaisons Ethernet. Le LAN 1 regroupe PC1, SW1 et `GigabitEthernet0/0` de R1 ; le LAN 2 ne contient que PC2 et `GigabitEthernet0/1` de R1. Deux domaines de broadcast distincts sont donc présents.*

## Tableau des équipements

| Équipement | Modèle | Interfaces utilisées | Adresse IP | Rôle |
|---|---|---|---|---|
| PC1 | PC-PT | FastEthernet0 | 192.168.10.10/24 | Hôte du LAN 1 |
| SW1 | Cisco 2960 | FastEthernet0/1, FastEthernet0/2, Vlan1 | 192.168.10.2/24 | Commutation de niveau 2 et gestion |
| R1 | Cisco 1941 | GigabitEthernet0/0, GigabitEthernet0/1 | 192.168.10.1/24 et 192.168.20.1/24 | Routage entre LAN |
| PC2 | PC-PT | FastEthernet0 | 192.168.20.10/24 | Hôte du LAN 2 |

## Câblage détaillé

| De | Vers | Type de câble | Remarque |
|---|---|---|---|
| PC1 `FastEthernet0` | SW1 `FastEthernet0/1` | Copper Straight-Through | Liaison hôte vers switch |
| SW1 `FastEthernet0/2` | R1 `GigabitEthernet0/0` | Copper Straight-Through | Liaison switch vers routeur |
| R1 `GigabitEthernet0/1` | PC2 `FastEthernet0` | Copper Straight-Through | Connexion directe routeur vers hôte |

⚠️ Avec un câble **Copper Crossover** entre le routeur et PC2, Packet Tracer peut également établir la liaison ; le câble droit reste le choix standard dans ce TP.
