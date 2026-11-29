# 03. Schémas et diagrammes — adressage IPv4 et subnetting

## 1. Topologie VLSM du chapitre

```mermaid
graph LR
    PC1["PC1 - 192.168.1.10/24"]
    R1["R1 1941 - G0/0 10.0.12.1/30 - G0/1 192.168.1.1/24"]
    R2["R2 2911 - G0/0 10.0.12.2/30 - G0/1 10.0.23.1/30 - G0/2 192.168.2.1/24"]
    R3["R3 1941 - G0/0 10.0.23.2/30 - G0/1 192.168.3.1/24"]
    PC2["PC2 - 192.168.2.10/24"]
    PC3["PC3 - 192.168.3.10/24"]
    PC1 --- R1
    R1 ---|"Lien /30 - 10.0.12.0"| R2
    R2 ---|"Lien /30 - 10.0.23.0"| R3
    R2 --- PC2
    R3 --- PC3
```

*Légende : les liens entre routeurs utilisent un masque /30 (2 hôtes) ; chaque LAN dispose d'un /24. Le routeur R2, de modèle 2911, possède trois interfaces GigabitEthernet.*

## 2. Découpage binaire d'une adresse /26

```mermaid
graph TB
    A["Adresse 192.168.1.130"] --> B["Écriture binaire du 4e octet : 10000010"]
    B --> C["Masque /26 : 11111111.11111111.11111111.11000000"]
    C --> D["ET bit à bit : réseau 192.168.1.128"]
    D --> E["Bits hôtes à 0 : premier hôte 192.168.1.129"]
    D --> F["Bits hôtes à 1 : broadcast 192.168.1.191"]
    E --> G["Dernier hôte : 192.168.1.190"]
```

*Légende : les 26 bits à 1 du masque délimitent la partie réseau ; les 6 bits restants définissent 64 adresses, dont 62 utilisables par les hôtes.*

## 3. Organisation des blocs VLSM

```mermaid
graph TB
    BLANC["Bloc 192.168.0.0/16 - adresses privées RFC 1918"] --> L1["192.168.1.0/24 - LAN R1 - 254 hôtes"]
    BLANC --> L2["192.168.2.0/24 - LAN R2 - 254 hôtes"]
    BLANC --> L3["192.168.3.0/24 - LAN R3 - 254 hôtes"]
    B10["Bloc 10.0.0.0/8 - adresses privées RFC 1918"] --> P1["10.0.12.0/30 - lien R1-R2 - 2 hôtes"]
    B10 --> P2["10.0.23.0/30 - lien R2-R3 - 2 hôtes"]
```

*Légende : le VLSM attribue une taille de bloc adaptée à chaque besoin. Les blocs ne se chevauchent pas, ce qui garantit une table de routage non ambiguë.*
