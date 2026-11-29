# 28 — TP-01 : topologie Packet Tracer

## Schéma

```mermaid
flowchart LR
    subgraph LAN["Site unique — Entreprise.local"]
        PC1["PC1 — VLAN 10<br/>DHCP"]
        PC2["PC2 — VLAN 20<br/>DHCP"]
        DNS["Serveur-DNS / HTTP<br/>VLAN 10"]
        SW1["SW1 — 2960<br/>trunk Gi0/1"]
        R1["R1 — 2911<br/>router-on-a-stick"]
        PC1 -->|"Fa0/1"| SW1
        PC2 -->|"Fa0/2"| SW1
        DNS -->|"Fa0/3 et Fa0/4"| SW1
        SW1 -->|"Gi0/1 – Gi0/0 trunk 802.1Q"| R1
    end
    R1 -->|"Gi0/1 – Gi0/0<br/>10.0.0.0/30"| ISP["R-ISP — 2911<br/>Lo1 203.0.113.1<br/>Internet simulé"]
```

## Tableau des équipements

| Équipement | Modèle Packet Tracer | Rôle | Interface | Adresse IP \| VLAN |
|---|---|---|---|---|
| `R1` | Routeur 2911 | Inter-VLAN, DHCP, OSPF, NAT/PAT, ACL | `Gi0/0.10` | `192.168.10.1/24` \| VLAN 10 |
| `R1` | Routeur 2911 | Passerelle des invités | `Gi0/0.20` | `192.168.20.1/24` \| VLAN 20 |
| `R1` | Routeur 2911 | Lien WAN, NAT outside | `Gi0/1` | `10.0.0.1/30` |
| `SW1` | Switch 2960 | Accès et trunk 802.1Q | `Gi0/1` | trunk, VLAN 10 et 20 |
| `SW1` | Switch 2960 | Port utilisateur | `Fa0/1` | access VLAN 10 |
| `SW1` | Switch 2960 | Port invité | `Fa0/2` | access VLAN 20 |
| `SW1` | Switch 2960 | Port serveur DNS | `Fa0/3` | access VLAN 10 |
| `SW1` | Switch 2960 | Port serveur HTTP | `Fa0/4` | access VLAN 10 |
| `PC1` | PC générique | Poste utilisateur | `NIC` | DHCP, `192.168.10.100` attendu |
| `PC2` | PC générique | Poste invité | `NIC` | DHCP, `192.168.20.100` attendu |
| `Serveur-DNS` | Serveur générique | DNS interne | `NIC` | `192.168.10.53/24`, GW `.1` |
| `Serveur-HTTP` | Serveur générique | Site interne | `NIC` | `192.168.10.80/24`, GW `.1` |
| `R-ISP` | Routeur 2911 | Internet simulé, voisin OSPF | `Gi0/0` | `10.0.0.2/30` |
| `R-ISP` | Routeur 2911 | Cible HTTP externe | `Loopback1` | `203.0.113.1/32` |

## Câblage récapitulatif

| De | Vers | Type de câble |
|---|---|---|
| `PC1 NIC` | `SW1 Fa0/1` | Copper straight-through |
| `PC2 NIC` | `SW1 Fa0/2` | Copper straight-through |
| `Serveur-DNS NIC` | `SW1 Fa0/3` | Copper straight-through |
| `Serveur-HTTP NIC` | `SW1 Fa0/4` | Copper straight-through |
| `SW1 Gi0/1` | `R1 Gi0/0` | Copper straight-through |
| `R1 Gi0/1` | `R-ISP Gi0/0` | Copper cross-over |

⚠️ Dans Packet Tracer, un câble mal choisi est signalé par des LEDs orange : utiliser l'outil « Copper Cross-Over » entre deux ports d'équipements réseau de même type si les LEDs ne passent pas au vert.
