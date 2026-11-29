# 02. Schémas et diagrammes — Ethernet, MAC et ARP

## 1. Topologie du laboratoire : deux PC derrière un switch 2960

```mermaid
graph LR
    PC1["PC1 - 192.168.1.10/24 - MAC 0001.6440.1234"]
    SW1["SW1 - Cisco 2960 - Fa0/1 et Fa0/2 - Vlan1 192.168.1.2"]
    PC2["PC2 - 192.168.1.20/24 - MAC 0002.1745.5678"]
    PC1 ---|"Fa0 vers Fa0/1"| SW1
    SW1 ---|"Fa0/2 vers Fa0"| PC2
```

*Légende : les deux PC et l'interface de gestion du switch appartiennent au même domaine de broadcast, le VLAN 1. Chaque liaison constitue un domaine de collision distinct, exploité ici en full-duplex.*

## 2. Échange ARP Request et ARP Reply

```mermaid
sequenceDiagram
    participant PC1
    participant SW1 as SW1 (2960)
    participant PC2
    PC1->>SW1: ARP Request en broadcast FF:FF:FF:FF:FF:FF : qui a 192.168.1.20 ?
    SW1->>PC2: Inondation de la trame sur Fa0/2
    PC2->>SW1: ARP Reply unicast : 192.168.1.20 est 0002.1745.5678
    SW1->>PC1: Transmission vers Fa0/1 (MAC destination connue)
    Note over PC1,PC2: Les caches ARP sont remplis, la table MAC de SW1 aussi
```

*Légende : la demande utilise une adresse de broadcast de couche 2, la réponse est unicast. Le switch apprend l'adresse MAC source de chaque trame reçue et limite ainsi les transmissions inutiles.*

## 3. Encapsulation d'une trame Ethernet transportant un paquet IP

```mermaid
graph TB
    A["Données applicatives"] --> B["Paquet IP : source 192.168.1.10 - destination 192.168.1.20"]
    B --> C["Trame Ethernet : MAC source 0001.6440.1234 - MAC destination 0002.1745.5678"]
    C --> D["EtherType 0x0800 : IPv4"]
    D --> E["FCS : contrôle CRC en fin de trame"]
    E --> F["Bits transmis sur le câble cuivre"]
```

*Légende : le champ EtherType indique au récepteur quel protocole de couche 3 est encapsulé. Le FCS permet de détecter une corruption de la trame, qui est alors silencieusement abandonnée.*

## 4. Comparaison hub et switch

```mermaid
graph TB
    subgraph Hub["Hub - ancien équipement"]
        H1["Port 1"] --- HUB["Répétition des bits sur tous les ports"]
        HUB --- H2["Port 2"]
        HUB --- H3["Port 3"]
    end
    subgraph Switch["Switch 2960"]
        S1["Fa0/1"] --- SW["Table MAC : filtrage par destination"]
        SW --- S2["Fa0/2"]
        SW --- S3["Fa0/3"]
    end
```

*Légende : le hub répète aveuglément chaque bit et impose un domaine de collision unique ; le switch lit l'adresse MAC destination et n'émet que sur le port utile, sauf broadcast ou adresse inconnue.*
