# Topologie du TP-01

## Schéma Packet Tracer

```mermaid
flowchart LR
    R1["R1\n192.168.10.1/24\ng0/0"] -->|"g0/3 - access VLAN 10"| SW1["SW1\nVLAN 10"]
    SW1 -->|"g0/1 - trunk 802.1Q\nVLAN 10 et 20"| SW2["SW2\nVLAN 10 et 20"]
    SW1 -->|"g0/2 - access VLAN 10"| PC1["PC1\n192.168.10.10/24"]
    SW2 -->|"g0/2 - access VLAN 10"| PC2["PC2\n192.168.10.20/24"]
```

## Équipements

| Équipement | Modèle | Interface | Rôle | VLAN |
|---|---|---|---|---|
| R1 | 2911 | `GigabitEthernet0/0` | Passerelle du VLAN 10 | 10 |
| SW1 | 3560-24PS | `GigabitEthernet0/3` | Port routeur, access | 10 |
| SW1 | 3560-24PS | `GigabitEthernet0/1` | Trunk vers SW2 | 10, 20 |
| SW1 | 3560-24PS | `GigabitEthernet0/2` | Port PC1, access | 10 |
| SW2 | 3560-24PS | `GigabitEthernet0/1` | Trunk vers SW1 | 10, 20 |
| SW2 | 3560-24PS | `GigabitEthernet0/2` | Port PC2, access | 10 |
| PC1 | PC-PT | `FastEthernet0` | Poste de référence | 10 |
| PC2 | PC-PT | `FastEthernet0` | Poste affecté par la panne | 10 |

## Câblage

| De | Vers | Type |
|---|---|---|
| R1 `g0/0` | SW1 `g0/3` | Copper Straight-Through |
| SW1 `g0/1` | SW2 `g0/1` | Copper Straight-Through |
| SW1 `g0/2` | PC1 `FastEthernet0` | Copper Straight-Through |
| SW2 `g0/2` | PC2 `FastEthernet0` | Copper Straight-Through |

## Point de défaillance

| Élément | État sain | État en panne |
|---|---|---|
| SW1 `g0/1` | `switchport trunk allowed vlan 10,20` | `switchport trunk allowed vlan 20` |
| Lien SW1-SW2 | `up/up` | `up/up` (inchangé) |
| PC2 vers R1 | 5 réponses | aucune réponse |

⚠️ Le maintien de l'état `up/up` est ce qui rend ce défaut trompeur : seule la comparaison des listes de VLAN autorisés permet de le localiser.
