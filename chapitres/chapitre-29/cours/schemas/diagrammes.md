# 29. Schémas et diagrammes du projet multisite

## Architecture des deux sites

```mermaid
flowchart LR
    subgraph A["Site A — redondé"]
        PCA["PC-A 192.168.10.10<br/>passerelle virtuelle .254"]
        SWA["SW-A 2960"]
        RA1["R-A1 192.168.10.1<br/>priorité HSRP 110<br/>Lo0 10.0.0.1"]
        RA2["R-A2 192.168.10.2<br/>priorité HSRP 100<br/>Lo0 10.0.0.2"]
        PCA --> SWA
        SWA --> RA1
        SWA --> RA2
    end
    ISP["R-ISP<br/>10.0.0.9 / NTP master<br/>203.0.113.1"]
    subgraph B["Site B"]
        RB1["R-B1 192.168.20.1<br/>Lo0 10.0.0.3"]
        SWB["SW-B 2960"]
        PCB["PC-B 192.168.20.10"]
        SUP["Serveur supervision<br/>192.168.20.50<br/>syslog / SNMP"]
        RB1 --> SWB
        PCB --> SWB
        SUP --> SWB
    end
    RA1 -->|"172.16.1.0/30 OSPF"| ISP
    RA2 -->|"172.16.2.0/30 OSPF"| ISP
    RB1 -->|"172.16.3.0/30 OSPF"| ISP
    RA1 -.->|"GRE + IPsec primaire"| RB1
    RA2 -.->|"GRE + IPsec secours"| RB1
```

La ligne pointillée est le tunnel : il transporte les flux inter-sites sans NAT, tandis que les liaisons vers le routeur ISP servent au routage des loopbacks et à la sortie Internet.

## Phases du projet

```mermaid
flowchart TD
    A["1. Cahier des charges<br/>sites, flux, contraintes"] --> B["2. Plan d'adressage<br/>LAN, WAN, loopbacks, tunnels"]
    B --> C["3. WAN et OSPF<br/>adjacences avec R-ISP"]
    C --> D["4. HSRP sur le site A"]
    D --> E["5. GRE et IPsec<br/>liste d'intérêt, crypto map"]
    E --> F["6. NAT avec exemption<br/>route-map"]
    F --> G["7. Supervision<br/>NTP, syslog, SNMP"]
    G --> H["8. Recette et rapport<br/>bascule, chiffrement, supervision"]
    H -->|"échec d'un test"| I["Analyse de la sortie show<br/>correction unique"]
    I --> D
```

## Bascule HSRP vue par les postes

```mermaid
sequenceDiagram
    participant P as PC-A
    participant A1 as R-A1 actif
    participant A2 as R-A2 standby
    P->>A1: ARP qui a 192.168.10.254
    A1-->>P: ARP reply pour le VIP
    Note over A1,A2: Gi0/1 de R-A1 passe down, priorité 110 à 80
    A2->>P: gratuitous ARP pour le VIP
    P->>A2: trafic vers la passerelle virtuelle
    Note over A1,A2: Gi0/1 revient, preempt rend R-A1 actif
```
