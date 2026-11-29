# TP-01 — Topologie

## Schéma Packet Tracer

```mermaid
graph LR
    PC1["PC1 - PC-PT - Fa0 - 192.168.1.10/24"]
    SW1["SW1 - Cisco 2960 - Fa0/1 et Fa0/2 - Vlan1 192.168.1.2/24"]
    PC2["PC2 - PC-PT - Fa0 - 192.168.1.20/24"]
    PC1 -->|"Copper Straight-Through"| SW1
    SW1 -->|"Copper Straight-Through"| PC2
```

*Légende : les deux liaisons sont des segments Ethernet cuivre en full-duplex. Le switch appartient au VLAN 1 avec les deux PC : un seul domaine de broadcast, deux domaines de collision.*

## Tableau des équipements

| Équipement | Modèle | Interfaces utilisées | Adresse IP | Rôle |
|---|---|---|---|---|
| PC1 | PC-PT | FastEthernet0 | 192.168.1.10/24 | Hôte émetteur des requêtes ARP et ICMP |
| SW1 | Cisco 2960 | FastEthernet0/1, FastEthernet0/2, Vlan1 | 192.168.1.2/24 | Commutation de niveau 2 et gestion |
| PC2 | PC-PT | FastEthernet0 | 192.168.1.20/24 | Hôte destinataire des requêtes |

## Câblage détaillé

| De | Vers | Type de câble | Remarque |
|---|---|---|---|
| PC1 `FastEthernet0` | SW1 `FastEthernet0/1` | Copper Straight-Through | Liaison hôte vers switch |
| PC2 `FastEthernet0` | SW1 `FastEthernet0/2` | Copper Straight-Through | Liaison hôte vers switch |

⚠️ Aucun routeur ni passerelle par défaut n'est configuré dans ce TP : toute communication reste strictement locale au sous-réseau `192.168.1.0/24`.
