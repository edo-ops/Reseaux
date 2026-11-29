# Topologie — TP-01 Routage statique

## Schéma Packet Tracer

```mermaid
graph LR
    PC1[PC1 - 192.168.10.10 - passerelle .1] ---|"G0/0"| R1[R1]
    R1 ---|"G0/1 - 10.0.12.1"| L1[10.0.12.0/30]
    L1 ---|"G0/0 - 10.0.12.2"| R2[R2]
    R2 ---|"G0/2 - 192.168.20.1"| PC2[PC2 - 192.168.20.10]
    R2 ---|"G0/1 - 10.0.23.1"| L2[10.0.23.0/30]
    L2 ---|"G0/0 - 10.0.23.2"| R3[R3]
    R3 ---|"G0/1 - 192.168.30.1"| PC3[PC3 - 192.168.30.10]
```

R2 est le routeur central : il relie les deux liens point à point et son propre LAN. R3 utilise une route par défaut vers R2.

## Équipements

| Équipement | Modèle Packet Tracer | Quantité | Interfaces utilisées |
|---|---|---|---|
| R1 | 2911 | 1 | `G0/0` LAN 10, `G0/1` lien 10.0.12.0/30 |
| R2 | 2911 | 1 | `G0/0` lien 10.0.12.0/30, `G0/1` lien 10.0.23.0/30, `G0/2` LAN 20 |
| R3 | 2911 | 1 | `G0/0` lien 10.0.23.0/30, `G0/1` LAN 30 |
| PC1 | PC-PT | 1 | Carte réseau FastEthernet |
| PC2 | PC-PT | 1 | Carte réseau FastEthernet |
| PC3 | PC-PT | 1 | Carte réseau FastEthernet |
| Câbles | Copper straight-through | 6 | 2 liens routeur—routeur et 3 accès PC |

## Routes à installer

| Routeur | Préfixe distant | Next-hop | Type |
|---|---|---|---|
| R1 | `192.168.20.0/24` | `10.0.12.2` | Statique |
| R1 | `192.168.30.0/24` | `10.0.12.2` | Statique |
| R2 | `192.168.10.0/24` | `10.0.12.1` | Statique |
| R2 | `192.168.30.0/24` | `10.0.23.2` | Statique |
| R3 | `0.0.0.0/0` | `10.0.23.1` | Par défaut |
