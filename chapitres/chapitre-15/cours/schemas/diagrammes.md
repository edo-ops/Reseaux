# 15. Schémas et diagrammes : OSPF multi-zones

## 15.1 Hiérarchie des zones du TP

```mermaid
flowchart LR
    subgraph Area10["Area 10 - zone non backbone"]
        R3["R3<br/>192.168.30.0/24<br/>192.168.31.0/24"]
    end
    subgraph Area0["Area 0 - backbone"]
        R1["R1<br/>LAN A 192.168.10.0/24"]
        R2["R2 - ABR et ASBR<br/>Loopback 2.2.2.2/32"]
    end
    EXT["Statique 172.16.99.0/24"]
    R1 ---|"10.0.12.0/30"| R2
    R2 ---|"10.0.23.0/30"| R3
    EXT -.->|"redistribute static subnets"| R2
```

Tout échange entre R1 et R3 traverse l'ABR R2, seul routeur connecté aux deux zones.

## 15.2 Circulation des LSA et résumé

```mermaid
flowchart TD
    A["R3 annonce 192.168.30.0/24 et 192.168.31.0/24<br/>LSA type 1 dans l'area 10"] --> B["R2 ABR reçoit les LSA internes"]
    B --> C["area 10 range 192.168.30.0 255.255.254.0"]
    C --> D["LSA type 3 unique 192.168.30.0/23<br/>vers l'area 0"]
    D --> E["R1 installe une route O IA"]
    F["Statique 172.16.99.0/24 sur R2"] --> G["redistribute static subnets"]
    G --> H["LSA type 5 inondée dans les zones"]
    H --> I["R3 installe une route O E2"]
```

## 15.3 Trajet d'un paquet inter-zones

```mermaid
sequenceDiagram
    participant PC1 as PC1 du LAN A
    participant R1 as R1 area 0
    participant R2 as R2 ABR
    participant R3 as R3 area 10

    PC1->>R1: trame vers 192.168.30.10
    R1->>R2: route O IA via 10.0.12.2
    R2->>R3: route O intra-zone via 10.0.23.1
    R3->>PC1: réponse routée via l'ABR
    Note over R1,R3: le backbone est toujours traversé
```

⚠️ Ce trajet suppose l'absence de virtual link, fonction non prise en charge par Packet Tracer.
