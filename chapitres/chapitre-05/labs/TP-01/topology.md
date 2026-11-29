# Topologie du TP-01 — Réseau IPv6

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1["PC1<br/>SLAAC dans 2001:db8:1:1::/64<br/>passerelle fe80::1"] ---|"G0/1 de R1"| R1["R1 Cisco 1941<br/>G0/1 : 2001:db8:1:1::1/64<br/>G0/0 : 2001:db8:1:12::1/64"]
    R1 ---|"Lien IPv6 2001:db8:1:12::/64"| R2["R2 Cisco 1941<br/>G0/0 : 2001:db8:1:12::2/64<br/>G0/1 : 2001:db8:1:2::1/64"]
    R2 ---|"G0/1 de R2"| PC2["PC2<br/>SLAAC dans 2001:db8:1:2::/64<br/>passerelle fe80::2"]
```

**Légende :** les rectangles désignent les équipements Cisco Packet Tracer ; les étiquettes indiquent les interfaces IOS et les préfixes IPv6 annoncés par les routeurs.

## Équipements

| Équipement | Modèle Packet Tracer | Rôle | Interfaces utilisées |
| --- | --- | --- | --- |
| R1 | Cisco 1941 | Routeur du LAN 1 et annonceur RA | G0/0 vers R2, G0/1 vers PC1 |
| R2 | Cisco 1941 | Routeur du LAN 2 et annonceur RA | G0/0 vers R1, G0/1 vers PC2 |
| PC1 | PC-PT | Hôte configuré en SLAAC auto | NIC vers R1 G0/1 |
| PC2 | PC-PT | Hôte configuré en SLAAC auto | NIC vers R2 G0/1 |

## Câblage

| Liaison | Type de câble | Remarque |
| --- | --- | --- |
| PC1 vers R1 G0/1 | Copper straight-through | Menu « Auto Config » sur PC1 |
| R1 G0/0 vers R2 G0/0 | Copper straight-through | Lien IPv6 /64 |
| R2 G0/1 vers PC2 | Copper straight-through | Menu « Auto Config » sur PC2 |

⚠️ Les deux PC obtiennent leur passerelle par défaut sous forme d'adresse link-local annoncée dans le Router Advertisement. Le détail des préfixes est donné dans [addressing.md](addressing.md).
