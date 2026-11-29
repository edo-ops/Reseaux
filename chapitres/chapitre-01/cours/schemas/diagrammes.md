# 01. Schémas et diagrammes — introduction aux réseaux

## 1. Topologie du chapitre : PC1—SW1—R1—PC2

```mermaid
graph LR
    PC1["PC1 - 192.168.10.10/24 - passerelle 192.168.10.1"]
    SW1["SW1 - switch 2960 - gestion 192.168.10.2"]
    R1["R1 - routeur 1941 - G0/0 192.168.10.1 - G0/1 192.168.20.1"]
    PC2["PC2 - 192.168.20.10/24 - passerelle 192.168.20.1"]
    PC1 ---|"Cuivre straight-through"| SW1
    SW1 ---|"Cuivre straight-through"| R1
    R1 ---|"Cuivre crossover ou straight-through"| PC2
```

*Légende : le trait plein représente une liaison Ethernet physique. SW1 appartient au domaine de broadcast de gauche (192.168.10.0/24) ; R1 possède une interface dans chacun des deux réseaux et sépare donc les domaines de broadcast.*

## 2. Encapsulation et désencapsulation d'une requête ICMP

```mermaid
graph TB
    A["PC1 : données ICMP Echo Request"] --> B["Couche 4 : segment TCP ou UDP selon l'application"]
    B --> C["Couche 3 : paquet IP - source 192.168.10.10 - destination 192.168.20.10"]
    C --> D["Couche 2 : trame Ethernet - MAC destination = G0/0 de R1"]
    D --> E["Couche 1 : bits sur le câble"]
    E --> F["SW1 : lecture de la trame et commutation"]
    F --> G["R1 : retrait de la trame, lecture IP, décision de routage"]
    G --> H["R1 : nouvelle trame vers PC2 sur G0/1"]
    H --> I["PC2 : retrait de l'en-tête IP puis de ICMP"]
```

*Légende : les flèches descendantes représentent l'encapsulation chez l'émetteur ; les flèches montantes symbolisent la désencapsulation chez le récepteur. Le routeur reconstruit la trame à chaque sortie, tandis que le paquet IP conserve ses adresses d'origine.*

## 3. Correspondance des couches OSI et TCP-IP

```mermaid
graph LR
    subgraph OSI["Modèle OSI - 7 couches"]
        O7["7 Application"] --> O6["6 Présentation"] --> O5["5 Session"] --> O4["4 Transport"] --> O3["3 Réseau"] --> O2["2 Liaison"] --> O1["1 Physique"]
    end
    subgraph TCPIP["Modèle TCP-IP - 4 couches"]
        T1["Application"] --> T2["Transport"] --> T3["Internet"] --> T4["Accès réseau"]
    end
    O7 -. "regroupement" .-> T1
    O4 -. "équivalence" .-> T2
    O3 -. "équivalence" .-> T3
    O2 -. "regroupement" .-> T4
```

*Légende : les traits pointillés indiquent les correspondances pédagogiques entre les deux modèles. Le modèle TCP-IP regroupe les trois premières couches OSI dans une seule couche Application.*
