# Topologie — TP-01 EtherChannel LACP

## Schéma Packet Tracer

```mermaid
graph LR
    PC1[PC1 - 192.168.10.11 - VLAN 10] ---|"Fa0/10"| SW1[SW1 - 2960]
    SW1 ---|"Fa0/1 - Fa0/1"| SW2[SW2 - 2960]
    SW1 ---|"Fa0/2 - Fa0/2"| SW2
    SW1 --- PO[Port-channel 1 - trunk - VLAN 10 et 99]
    SW2 --- PO
    SW2 ---|"Fa0/10"| PC2[PC2 - 192.168.10.12 - VLAN 10]
    SW1 --- M1[SW1 SVI - 192.168.99.11 - VLAN 99]
    SW2 --- M2[SW2 SVI - 192.168.99.12 - VLAN 99]
```

Les deux câbles entre SW1 et SW2 appartiennent au même canal logique. Le VLAN 10 transporte le trafic utilisateur, le VLAN 99 sert à la gestion des switches.

## Équipements

| Équipement | Modèle Packet Tracer | Quantité | Interfaces utilisées |
|---|---|---|---|
| SW1 | 2960-24TT | 1 | `Fa0/1`, `Fa0/2`, `Fa0/10`, `Po1`, SVI 10 et 99 |
| SW2 | 2960-24TT | 1 | `Fa0/1`, `Fa0/2`, `Fa0/10`, `Po1`, SVI 10 et 99 |
| PC1 | PC-PT | 1 | Carte réseau FastEthernet |
| PC2 | PC-PT | 1 | Carte réseau FastEthernet |
| Câbles | Copper straight-through | 4 | 2 membres LACP et 2 accès PC |

## Affectation des ports

| Switch | Port | Fonction | VLAN ou canal |
|---|---|---|---|
| SW1 | `Fa0/1` | Membre LACP vers SW2 | `Po1` |
| SW1 | `Fa0/2` | Membre LACP vers SW2 | `Po1` |
| SW1 | `Fa0/10` | Accès PC1 | VLAN 10 |
| SW2 | `Fa0/1` | Membre LACP vers SW1 | `Po1` |
| SW2 | `Fa0/2` | Membre LACP vers SW1 | `Po1` |
| SW2 | `Fa0/10` | Accès PC2 | VLAN 10 |
| SW1 et SW2 | `Po1` | Trunk du canal | VLAN 10 et 99 |

⚠️ Ne jamais configurer le trunk directement sur `Fa0/1` ou `Fa0/2` : les membres héritent des paramètres de `Port-channel 1`.
