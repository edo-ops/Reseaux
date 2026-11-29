# Topologie du TP-01 — TCP, UDP et ICMP

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1["PC1<br/>192.168.10.10/24"] ---|"G0/1 de R1"| R1["R1 Cisco 1941<br/>G0/1 : 192.168.10.1/24<br/>G0/0 : 10.0.0.1/30"]
    R1 ---|"Lien point à point 10.0.0.0/30"| R2["R2 Cisco 1941<br/>G0/0 : 10.0.0.2/30<br/>G0/1 : 192.168.20.1/24"]
    R2 ---|"G0/1 de R2"| SRV1["SRV1 Server-PT<br/>192.168.20.80/24<br/>HTTP et DNS actifs"]
```

**Légende :** les rectangles désignent les équipements déposés dans Cisco Packet Tracer ; les étiquettes de liens précisent les interfaces Cisco IOS et le réseau point à point utilisé entre les routeurs.

## Équipements

| Équipement | Modèle Packet Tracer | Rôle | Interfaces utilisées |
| --- | --- | --- | --- |
| R1 | Cisco 1941 | Routeur du LAN client | G0/0 vers R2, G0/1 vers PC1 |
| R2 | Cisco 1941 | Routeur du LAN serveur | G0/0 vers R1, G0/1 vers SRV1 |
| PC1 | PC-PT | Client HTTP et DNS | NIC vers R1 G0/1 |
| SRV1 | Server-PT | Serveur HTTP et DNS | NIC vers R2 G0/1 |

## Câblage

| Liaison | Type de câble | Remarque |
| --- | --- | --- |
| PC1 vers R1 G0/1 | Copper straight-through | Connexion hôte vers routeur |
| R1 G0/0 vers R2 G0/0 | Copper straight-through | Lien IPv4 /30 |
| R2 G0/1 vers SRV1 | Copper straight-through | Connexion routeur vers serveur |

⚠️ Les routeurs disposent d'un lien direct : aucune encapsulation ni configuration de switch n'est nécessaire pour ce TP. Le détail des adresses figure dans [addressing.md](addressing.md).
