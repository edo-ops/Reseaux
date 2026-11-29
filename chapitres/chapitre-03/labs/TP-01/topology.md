# TP-01 — Topologie

## Schéma Packet Tracer

```mermaid
graph LR
    PC1["PC1 - 192.168.1.10/24 - DG 192.168.1.1"]
    R1["R1 1941 - G0/1 192.168.1.1/24 - G0/0 10.0.12.1/30"]
    R2["R2 2911 - G0/0 10.0.12.2/30 - G0/1 10.0.23.1/30 - G0/2 192.168.2.1/24"]
    R3["R3 1941 - G0/0 10.0.23.2/30 - G0/1 192.168.3.1/24"]
    PC2["PC2 - 192.168.2.10/24 - DG 192.168.2.1"]
    PC3["PC3 - 192.168.3.10/24 - DG 192.168.3.1"]
    PC1 --- R1
    R1 ---|"10.0.12.0/30"| R2
    R2 ---|"10.0.23.0/30"| R3
    R2 --- PC2
    R3 --- PC3
```

*Légende : les liaisons entre routeurs sont des liens point à point en /30. Chaque routeur possède une interface dans un LAN /24 distinct. Les passerelles des PC correspondent à l'interface LAN du routeur attaché.*

## Tableau des équipements

| Équipement | Modèle | Interfaces utilisées | Adresses IP | Rôle |
|---|---|---|---|---|
| PC1 | PC-PT | FastEthernet0 | 192.168.1.10/24 | Hôte du LAN 1 |
| R1 | Cisco 1941 | GigabitEthernet0/0, GigabitEthernet0/1 | 10.0.12.1/30 et 192.168.1.1/24 | Routeur du LAN 1, next-hop vers R2 |
| R2 | Cisco 2911 | GigabitEthernet0/0, GigabitEthernet0/1, GigabitEthernet0/2 | 10.0.12.2/30, 10.0.23.1/30, 192.168.2.1/24 | Routeur central, trois réseaux connectés |
| R3 | Cisco 1941 | GigabitEthernet0/0, GigabitEthernet0/1 | 10.0.23.2/30 et 192.168.3.1/24 | Routeur du LAN 3 |
| PC2 | PC-PT | FastEthernet0 | 192.168.2.10/24 | Hôte du LAN 2 |
| PC3 | PC-PT | FastEthernet0 | 192.168.3.10/24 | Hôte du LAN 3 |

## Câblage détaillé

| De | Vers | Réseau | Type de câble |
|---|---|---|---|
| PC1 `Fa0` | R1 `GigabitEthernet0/1` | 192.168.1.0/24 | Copper Straight-Through |
| R1 `GigabitEthernet0/0` | R2 `GigabitEthernet0/0` | 10.0.12.0/30 | Copper Straight-Through |
| R2 `GigabitEthernet0/1` | R3 `GigabitEthernet0/0` | 10.0.23.0/30 | Copper Straight-Through |
| R2 `GigabitEthernet0/2` | PC2 `Fa0` | 192.168.2.0/24 | Copper Straight-Through |
| R3 `GigabitEthernet0/1` | PC3 `Fa0` | 192.168.3.0/24 | Copper Straight-Through |

⚠️ Le modèle 2911 est indispensable pour R2 sur cette topologie : le routeur 1941 ne dispose que de deux interfaces GigabitEthernet intégrées.
