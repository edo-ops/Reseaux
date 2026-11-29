# 30 — TP-01 : topologie Packet Tracer

## Schéma

```mermaid
flowchart LR
    subgraph SIEGE["Siège — Entreprise.local"]
        PD["PC direction<br/>VLAN 10 DHCP"]
        PA["PC administration<br/>VLAN 20 statique .10"]
        DNS["Serveur DNS DMZ<br/>VLAN 30 .53"]
        WEB["Serveur HTTP DMZ<br/>VLAN 30 .80"]
        SUP["Serveur supervision<br/>VLAN 20 .50"]
        CORE["SW-CORE 2960<br/>trunk Gi0/1"]
        RS["R-SIEGE 2911<br/>Gi0/0.10 .1<br/>Gi0/0.20 .1<br/>Gi0/0.30 .1"]
        PD --> CORE
        PA --> CORE
        DNS --> CORE
        WEB --> CORE
        SUP --> CORE
        CORE --> RS
    end
    ISP["R-ISP 2911<br/>Lo0 10.0.0.9 NTP<br/>Lo1 203.0.113.1"]
    subgraph AGENCE["Agence"]
        RA["R-AGENCE 2911<br/>Gi0/0 192.168.40.1<br/>Lo0 10.0.0.2"]
        SWA["SW-AG 2960"]
        PAG["PC agence<br/>VLAN 40 DHCP"]
        PAG --> SWA
        SWA --> RA
    end
    RS -->|"172.16.0.0/30 OSPF"| ISP
    RA -->|"172.16.1.0/30 OSPF"| ISP
    RS -.->|"Tunnel0 192.168.100.0/30 GRE + IPsec"| RA
```

## Tableau des équipements

| Équipement | Modèle PT | Interface ou service | Adresse \| rôle |
|---|---|---|---|
| `R-SIEGE` | 2911 | `Gi0/0` | trunk, sans IP, vers `SW-CORE Gi0/1` |
| `R-SIEGE` | 2911 | `Gi0/0.10` | `192.168.10.1/24` — VLAN 10, ACL 110 entrante, NAT inside |
| `R-SIEGE` | 2911 | `Gi0/0.20` | `192.168.20.1/24` — VLAN 20 administration |
| `R-SIEGE` | 2911 | `Gi0/0.30` | `192.168.30.1/24` — DMZ, NAT inside |
| `R-SIEGE` | 2911 | `Gi0/1` | `172.16.0.1/30` — WAN, NAT outside, crypto map |
| `R-SIEGE` | 2911 | `Loopback0` / `Tunnel0` | `10.0.0.1/32` / `192.168.100.1/30` |
| `SW-CORE` | 2960 | `Fa0/1` à `Fa0/5` | `.10` direction, `.20` admin, `.53` DNS, `.80` HTTP, `.50` supervision |
| `R-AGENCE` | 2911 | `Gi0/0` / `Gi0/1` | `192.168.40.1/24` / `172.16.1.1/30` |
| `R-AGENCE` | 2911 | `Loopback0` / `Tunnel0` | `10.0.0.2/32` / `192.168.100.2/30` |
| `SW-AG` | 2960 | `Fa0/1`, `Gi0/1` | PC agence, R-AGENCE |
| `R-ISP` | 2911 | `Gi0/0` / `Gi0/1` | `172.16.0.2/30` / `172.16.1.2/30` |
| `R-ISP` | 2911 | `Loopback0` / `Loopback1` | `10.0.0.9/32` NTP / `203.0.113.1/32` Internet |
| `PC direction` | PC | `NIC` | DHCP, `192.168.10.100` attendu |
| `PC administration` | PC | `NIC` | `192.168.20.10/24`, GW `.1` |
| `Serveur DNS` | Serveur PT | `NIC` | `192.168.30.53/24`, GW `.1` |
| `Serveur HTTP` | Serveur PT | `NIC` | `192.168.30.80/24`, GW `.1` |
| `Serveur supervision` | Serveur PT | `NIC` | `192.168.20.50/24`, GW `.1` |
| `PC agence` | PC | `NIC` | DHCP, `192.168.40.100` attendu |

## Répartition des ports SW-CORE

| Port | VLAN | Équipement |
|---|---|---|
| `Fa0/1` | 10 | PC direction |
| `Fa0/2` | 20 | PC administration |
| `Fa0/3` | 30 | Serveur DNS |
| `Fa0/4` | 30 | Serveur HTTP |
| `Fa0/5` | 20 | Serveur supervision |
| `Gi0/1` | trunk 10,20,30 | `R-SIEGE Gi0/0` |

⚠️ Le trunk ne transporte que les trois VLAN du siège : le VLAN 40 reste dans l'agence et traverse le tunnel, pas le trunk.
