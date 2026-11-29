# 28. Schémas et diagrammes du projet

## Architecture fonctionnelle

```mermaid
flowchart LR
    PC1["PC1 — VLAN 10<br/>DHCP 192.168.10.x"] --> SW1["SW1 — 2960<br/>VLAN 10 et 20<br/>trunk Gi0/1"]
    PC2["PC2 — VLAN 20<br/>DHCP 192.168.20.x"] --> SW1
    DNS["Serveur DNS/HTTP PT<br/>192.168.10.53 / .80<br/>VLAN 10"] --> SW1
    SW1 -->|"802.1Q Gi0/1"| R1["R1 — 2911<br/>Gi0/0.10 .1<br/>Gi0/0.20 .1"]
    R1 -->|"10.0.0.0/30"| ISP["R-ISP<br/>Lo1 203.0.113.1<br/>Internet simulé"]
    R1 -.->|"OSPF area 0"| ISP
    R1 -.->|"PAT vers Gi0/1"| ISP
```

Lecture : le trunk est le seul lien entre la couche d'accès et le routeur ; le DNS et le serveur HTTP sont dans le VLAN 10 ; Internet est représenté par l'interface Loopback1 du routeur ISP.

## Phases du projet

```mermaid
flowchart TD
    A["1. Analyse du cahier des charges"] --> B["2. Conception<br/>topologie et adressage"]
    B --> C["3. Déploiement Packet Tracer<br/>switch, routeur, serveurs, PC"]
    C --> D["4. Vérifications couche 2<br/>show vlan brief, show interfaces trunk"]
    D --> E["5. Vérifications couche 3 et services<br/>show ip route, DHCP, DNS"]
    E --> F["6. Recette<br/>ping, HTTP, NAT, ACL"]
    F --> G["7. Documentation et soutenance"]
    E -->|"échec"| H["Diagnostic ciblé puis nouveau test"]
    H --> C
    F -->|"échec"| H
```

## Chemin d'une requête HTTP du VLAN 10 vers Internet

```mermaid
sequenceDiagram
    participant P as PC1 192.168.10.100
    participant R as R1
    participant I as R-ISP 203.0.113.1
    P->>R: requête DNS au 192.168.10.53
    R->>P: réponse DNS (via VLAN 10)
    P->>R: TCP SYN vers 203.0.113.1:80
    R->>R: NAT PAT inside vers Gi0/1
    R->>I: paquet source 10.0.0.1:1025
    I->>R: réponse vers 10.0.0.1:1025
    R->>P: traduction inverse, réponse HTTP
```
