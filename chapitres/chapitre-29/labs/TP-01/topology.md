# 29 — TP-01 : topologie Packet Tracer

## Schéma

```mermaid
flowchart LR
    subgraph SA["Site A — passerelle redondée"]
        PCA["PC-A 192.168.10.10"]
        SWA["SW-A 2960"]
        RA1["R-A1 2911<br/>Gi0/0 .1<br/>Gi0/1 172.16.1.1<br/>Lo0 10.0.0.1"]
        RA2["R-A2 2911<br/>Gi0/0 .2<br/>Gi0/1 172.16.2.1<br/>Lo0 10.0.0.2"]
        VIP["HSRP 10<br/>192.168.10.254"]
        PCA --> SWA
        SWA --> RA1
        SWA --> RA2
        VIP --- RA1
        VIP --- RA2
    end
    ISP["R-ISP 2911<br/>Gi0/0 .2<br/>Gi0/1 .2<br/>Gi0/2 .2<br/>Lo0 10.0.0.9<br/>Lo1 203.0.113.1"]
    subgraph SB["Site B"]
        RB1["R-B1 2911<br/>Gi0/0 192.168.20.1<br/>Gi0/1 172.16.3.1<br/>Lo0 10.0.0.3"]
        SWB["SW-B 2960"]
        PCB["PC-B 192.168.20.10"]
        SUP["Serveur supervision<br/>192.168.20.50"]
        RB1 --> SWB
        PCB --> SWB
        SUP --> SWB
    end
    RA1 -->|"WAN A1"| ISP
    RA2 -->|"WAN A2"| ISP
    RB1 -->|"WAN B"| ISP
    RA1 -.->|"Tunnel0 192.168.100.0/30"| RB1
    RA2 -.->|"Tunnel0 192.168.100.4/30"| RB1
```

Les traits pointillés représentent les interfaces Tunnel chiffrées ; les traits pleins sont les liens WAN OSPF clairs.

## Tableau des équipements

| Équipement | Modèle PT | Interface | Adresse \| fonction |
|---|---|---|---|
| `R-A1` | 2911 | `Gi0/0` | `192.168.10.1/24` — LAN A, HSRP priorité 110 |
| `R-A1` | 2911 | `Gi0/1` | `172.16.1.1/30` — WAN, NAT outside, crypto map |
| `R-A1` | 2911 | `Loopback0` | `10.0.0.1/32` — source GRE, router-id |
| `R-A1` | 2911 | `Tunnel0` | `192.168.100.1/30` — tunnel primaire |
| `R-A2` | 2911 | `Gi0/0` | `192.168.10.2/24` — LAN A, HSRP priorité 100 |
| `R-A2` | 2911 | `Gi0/1` | `172.16.2.1/30` — WAN, NAT outside, crypto map |
| `R-A2` | 2911 | `Loopback0` | `10.0.0.2/32` — source GRE, router-id |
| `R-A2` | 2911 | `Tunnel0` | `192.168.100.5/30` — tunnel de secours |
| `R-B1` | 2911 | `Gi0/0` | `192.168.20.1/24` — LAN B, NAT inside |
| `R-B1` | 2911 | `Gi0/1` | `172.16.3.1/30` — WAN, NAT outside, crypto map |
| `R-B1` | 2911 | `Loopback0` | `10.0.0.3/32` — destination GRE, router-id |
| `R-B1` | 2911 | `Tunnel0` / `Tunnel1` | `192.168.100.2/30` / `192.168.100.6/30` |
| `R-ISP` | 2911 | `Gi0/0` / `Gi0/1` / `Gi0/2` | `172.16.1.2/30` / `172.16.2.2/30` / `172.16.3.2/30` |
| `R-ISP` | 2911 | `Loopback0` / `Loopback1` | `10.0.0.9/32` NTP / `203.0.113.1/32` Internet simulé |
| `SW-A` | 2960 | `Fa0/1`, `Fa0/2`, `Gi0/1` | PC-A, R-A1 et R-A2, trunk/up-link |
| `SW-B` | 2960 | `Fa0/1`, `Fa0/2`, `Gi0/1` | PC-B, serveur, R-B1 |
| `PC-A` | PC | `NIC` | `192.168.10.10/24`, passerelle `192.168.10.254` |
| `PC-B` | PC | `NIC` | `192.168.20.10/24`, passerelle `192.168.20.1` |
| `Serveur-Sup` | Serveur générique | `NIC` | `192.168.20.50/24`, syslog et SNMP |

## Câblage récapitulatif

| De | Vers | Remarque |
|---|---|---|
| `PC-A NIC` | `SW-A Fa0/1` | Straight-through, VLAN 10 |
| `R-A1 Gi0/0` | `SW-A Fa0/2` | Straight-through, VLAN 10 |
| `R-A2 Gi0/0` | `SW-A Fa0/3` | Straight-through, VLAN 10 |
| `R-A1 Gi0/1` | `R-ISP Gi0/0` | Cross-over, `172.16.1.0/30` |
| `R-A2 Gi0/1` | `R-ISP Gi0/1` | Cross-over, `172.16.2.0/30` |
| `R-B1 Gi0/1` | `R-ISP Gi0/2` | Cross-over, `172.16.3.0/30` |
| `PC-B NIC`, `Serveur-Sup NIC`, `R-B1 Gi0/0` | `SW-B Fa0/1`, `Fa0/2`, `Gi0/1` | Straight-through, VLAN 1 |

⚠️ Les deux routeurs du site A et le PC doivent être dans le même VLAN d'accès : un trunk entre `SW-A` et les routeurs n'est pas nécessaire ici, contrairement au chapitre 28.
