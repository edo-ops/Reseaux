# TP 01 — Topologie

Deux commutateurs Cisco reliés par un trunk 802.1Q, avec deux PC par commutateur répartis dans les VLAN 10 et 20.

```mermaid
flowchart TB
    subgraph SW1_Z["SW1 - Catalyst 2960"]
        SW1["SW1"]
        PC1["PC1<br/>VLAN 10<br/>192.168.10.10"]
        PC2["PC2<br/>VLAN 20<br/>192.168.20.10"]
    end
    subgraph SW2_Z["SW2 - Catalyst 2960"]
        SW2["SW2"]
        PC3["PC3<br/>VLAN 10<br/>192.168.10.11"]
        PC4["PC4<br/>VLAN 20<br/>192.168.20.11"]
    end
    PC1 ---|"G0/2 access VLAN 10"| SW1
    PC2 ---|"G0/3 access VLAN 20"| SW1
    SW1 ---|"trunk G0/1 - G0/1<br/>802.1Q, VLAN 10 et 20"| SW2
    SW2 ---|"G0/2 access VLAN 10"| PC3
    SW2 ---|"G0/3 access VLAN 20"| PC4
```

## Équipements et câblage

| Équipement | Modèle Packet Tracer | Quantité | Port local | Connexion | Rôle |
|---|---|---|---|---|---|
| SW1 | 2960-24TT | 1 | G0/1 | SW2 G0/1 | Trunk 802.1Q |
| SW1 | 2960-24TT | — | G0/2 | PC1 | Access VLAN 10 |
| SW1 | 2960-24TT | — | G0/3 | PC2 | Access VLAN 20 |
| SW2 | 2960-24TT | 1 | G0/1 | SW1 G0/1 | Trunk 802.1Q |
| SW2 | 2960-24TT | — | G0/2 | PC3 | Access VLAN 10 |
| SW2 | 2960-24TT | — | G0/3 | PC4 | Access VLAN 20 |
| PC1 | PC-PT | 1 | FastEthernet0 | SW1 G0/2 | Hôte VLAN 10 |
| PC2 | PC-PT | 1 | FastEthernet0 | SW1 G0/3 | Hôte VLAN 20 |
| PC3 | PC-PT | 1 | FastEthernet0 | SW2 G0/2 | Hôte VLAN 10 |
| PC4 | PC-PT | 1 | FastEthernet0 | SW2 G0/3 | Hôte VLAN 20 |

## Type de câbles dans Packet Tracer

| Lien | Câble à utiliser |
|---|---|
| PC vers commutateur | Copper Straight-Through |
| Commutateur vers commutateur | Copper Cross-Over (ou Straight-Through avec auto-MDIX) |

⚠️ Utilisez les ports `GigabitEthernet0/1` à `0/3` annoncés : l'ordre des interfaces doit correspondre aux configurations fournies.

Voir le [plan d'adressage](addressing.md) et les [configurations IOS](configurations/running-config.txt).
