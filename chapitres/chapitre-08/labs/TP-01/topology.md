# TP 01 — Topologie

Un routeur R1 relié par un trunk à SW1, deux commutateurs trunkés ensemble et quatre PC répartis dans les VLAN 10 et 20.

```mermaid
flowchart TB
    R1["R1 - 2911<br/>G0/0 : trunk 802.1Q"]
    SW1["SW1 - 2960"]
    SW2["SW2 - 2960"]
    PC1["PC1<br/>VLAN 10<br/>192.168.10.10"]
    PC2["PC2<br/>VLAN 20<br/>192.168.20.10"]
    PC3["PC3<br/>VLAN 10<br/>192.168.10.11"]
    PC4["PC4<br/>VLAN 20<br/>192.168.20.11"]
    R1 ---|"G0/0 - SW1 G0/1"| SW1
    SW1 ---|"G0/2 - SW2 G0/1 (trunk)"| SW2
    PC1 ---|"SW1 G0/3 access VLAN 10"| SW1
    PC2 ---|"SW1 G0/4 access VLAN 20"| SW1
    PC3 ---|"SW2 G0/2 access VLAN 10"| SW2
    PC4 ---|"SW2 G0/3 access VLAN 20"| SW2
```

## Équipements et câblage

| Équipement | Modèle Packet Tracer | Port local | Connexion | Rôle |
|---|---|---|---|---|
| R1 | 2911 | G0/0 | SW1 G0/1 | Trunk vers sous-interfaces .10 et .20 |
| SW1 | 2960-24TT | G0/1 | R1 G0/0 | Trunk vers le routeur |
| SW1 | 2960-24TT | G0/2 | SW2 G0/1 | Trunk inter-switch |
| SW1 | 2960-24TT | G0/3 | PC1 | Access VLAN 10 |
| SW1 | 2960-24TT | G0/4 | PC2 | Access VLAN 20 |
| SW2 | 2960-24TT | G0/1 | SW1 G0/2 | Trunk inter-switch |
| SW2 | 2960-24TT | G0/2 | PC3 | Access VLAN 10 |
| SW2 | 2960-24TT | G0/3 | PC4 | Access VLAN 20 |
| PC1 à PC4 | PC-PT | FastEthernet0 | SW1 ou SW2 | Hôtes des VLAN 10 et 20 |

## Câbles Packet Tracer

| Lien | Câble |
|---|---|
| Routeur vers commutateur | Copper Straight-Through |
| Commutateur vers commutateur | Copper Cross-Over ou Straight-Through avec auto-MDIX |
| PC vers commutateur | Copper Straight-Through |

⚠️ Le module `HWIC-2T` ou `NM-1GE` n'est pas nécessaire : le port `GigabitEthernet0/0` du 2911 suffit. Si votre routeur n'affiche que `FastEthernet0/0`, adaptez les commandes en conséquence.

Voir le [plan d'adressage](addressing.md) et les [configurations IOS](configurations/running-config.txt).
