# 30. Schémas et diagrammes du projet final

## Architecture du SI

```mermaid
flowchart LR
    subgraph S["Siège"]
        P10["PC direction VLAN 10<br/>DHCP"]
        P20["PC administration VLAN 20<br/>192.168.20.10"]
        DMZ["Serveurs DMZ VLAN 30<br/>DNS .53 — HTTP .80"]
        SUP["Serveur supervision VLAN 20<br/>192.168.20.50"]
        CORE["SW-CORE 2960<br/>VLAN 10 / 20 / 30"]
        RS["R-SIEGE 2911<br/>router-on-a-stick<br/>DHCP, ACL, NAT, IPsec"]
        P10 --> CORE
        P20 --> CORE
        DMZ --> CORE
        SUP --> CORE
        CORE -->|"trunk 802.1Q"| RS
    end
    ISP["R-ISP 2911<br/>OSPF, NTP master<br/>203.0.113.1 Internet simulé"]
    subgraph A["Agence"]
        RA["R-AGENCE 2911<br/>DHCP VLAN 40, IPsec"]
        SWA["SW-AG 2960"]
        P40["PC agence VLAN 40<br/>DHCP"]
        P40 --> SWA
        SWA --> RA
    end
    RS -->|"172.16.0.0/30"| ISP
    RA -->|"172.16.1.0/30"| ISP
    RS -.->|"GRE + IPsec 192.168.100.0/30"| RA
```

## Phases de déploiement et d'audit

```mermaid
flowchart TD
    A["1. Cadrage<br/>flux et contraintes"] --> B["2. Conception<br/>adressage, VLAN, tunnel"]
    B --> C["3. Déploiement<br/>IOS et Packet Tracer"]
    C --> D["4. Recette fonctionnelle<br/>tests positifs et négatifs"]
    D --> E["5. Audit<br/>running-config, route, ACL"]
    E --> F["6. Rapport<br/>écarts, risques, recommandations"]
    F --> G["7. Soutenance<br/>explication des choix"]
    D -->|"test en échec"| H["Analyse ciblée<br/>une correction à la fois"]
    H --> C
    E -->|"écart majeur"| H
```

## Matrice de flux attendus

```mermaid
flowchart LR
    U["VLAN 10 Utilisateurs"] -->|"HTTP, DNS autorisés"| D["DMZ VLAN 30"]
    U -.->|"interdit + ACL 110"| ADM["VLAN 20 Administration"]
    ADM -->|"SSH uniquement"| RT["Routeurs siège et agence"]
    SI["R-SIEGE"] -->|"GRE chiffré, sans NAT"| AG["R-AGENCE"]
    U -->|"PAT autorisé"| NET["Internet simulé"]
    D -.->|"pas de NAT sortant"| NET
    RT -->|"syslog, SNMP, NTP"| SUP["Serveur supervision"]
```
