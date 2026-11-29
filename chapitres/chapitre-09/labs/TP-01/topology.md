# TP 01 — Topologie

Trois commutateurs Cisco reliés en triangle (boucle physique), avec un PC par commutateur dans le VLAN 1.

```mermaid
flowchart TB
    SW1["SW1 - racine<br/>priorité 4096"]
    SW2["SW2 - priorité 8192"]
    SW3["SW3 - priorité 32768"]
    PC1["PC1 - 192.168.1.10"]
    PC2["PC2 - 192.168.1.11"]
    PC3["PC3 - 192.168.1.12"]
    SW1 ---|"G0/1 - G0/1"| SW2
    SW2 ---|"G0/2 - G0/2<br/>port alternate de SW3"| SW3
    SW3 ---|"G0/1 - G0/2"| SW1
    PC1 ---|"SW1 G0/3"| SW1
    PC2 ---|"SW2 G0/3"| SW2
    PC3 ---|"SW3 G0/3"| SW3
```

## Équipements et câblage

| Équipement | Modèle Packet Tracer | Port local | Connexion | Rôle initial |
|---|---|---|---|---|
| SW1 | 2960-24TT | G0/1 | SW2 G0/1 | Designated, vers la racine |
| SW1 | 2960-24TT | G0/2 | SW3 G0/1 | Designated, racine |
| SW1 | 2960-24TT | G0/3 | PC1 | Access, edge port |
| SW2 | 2960-24TT | G0/1 | SW1 G0/1 | Root port |
| SW2 | 2960-24TT | G0/2 | SW3 G0/2 | Designated |
| SW2 | 2960-24TT | G0/3 | PC2 | Access, edge port |
| SW3 | 2960-24TT | G0/1 | SW1 G0/2 | Root port |
| SW3 | 2960-24TT | G0/2 | SW2 G0/2 | Alternate, discarding |
| SW3 | 2960-24TT | G0/3 | PC3 | Access, edge port |
| PC1 à PC3 | PC-PT | FastEthernet0 | SW1, SW2 ou SW3 | Hôtes du VLAN 1 |

## Câbles Packet Tracer

| Lien | Câble |
|---|---|
| Commutateur vers commutateur | Copper Cross-Over ou Straight-Through avec auto-MDIX |
| PC vers commutateur | Copper Straight-Through |

⚠️ Les trois liens entre commutateurs doivent être actifs au départ : c'est la boucle physique que STP doit neutraliser. N'éteignez aucun port avant l'étape de bascule du TP.

Voir le [plan d'adressage](addressing.md) et les [configurations IOS](configurations/running-config.txt).
