# Topologie du TP-01 — Switch Cisco IOS 2960

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1["PC1<br/>192.168.1.10/24<br/>client SSH"] ---|"Fa0/1 du switch"| SW1["SW1 Cisco 2960-24TT<br/>VLAN 1 : 192.168.1.2/24<br/>SSH v2 actif"]
    SW1 ---|"Fa0/2 du switch"| PC2["PC2<br/>192.168.1.11/24<br/>hote du meme VLAN"]
```

**Légende :** les rectangles désignent les équipements déposés dans Cisco Packet Tracer ; les étiquettes de liens indiquent les ports FastEthernet du switch Cisco IOS.

## Équipements

| Équipement | Modèle Packet Tracer | Rôle | Connexion |
| --- | --- | --- | --- |
| SW1 | Cisco 2960-24TT | Switch de gestion et serveur SSH | Console + VLAN 1 |
| PC1 | PC-PT | Administration SSH du switch | Fa0/1 |
| PC2 | PC-PT | Second hôte du VLAN 1 | Fa0/2 |

## Câblage

| Liaison | Type de câble | Remarque |
| --- | --- | --- |
| PC1 vers SW1 Fa0/1 | Copper straight-through | Connexion d'hôte à switch |
| PC2 vers SW1 Fa0/2 | Copper straight-through | Connexion d'hôte à switch |

⚠️ Le management du switch utilise l'interface logique VLAN 1 : au moins un des deux ports doit être actif pour que l'interface `Vlan1` passe `up/up`. Le plan d'adresses figure dans [addressing.md](addressing.md).
