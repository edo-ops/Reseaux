# Routage inter-VLAN — schémas et diagrammes

## 1. Topologie router-on-a-stick

Le routeur ne dispose que d'un lien physique vers le domaine de commutation ; ses deux sous-interfaces partagent `G0/0` mais appartiennent à des VLAN différents.

```mermaid
flowchart LR
    R["R1 - routeur 2911<br/>G0/0 trunk 802.1Q"]
    S1["SW1 - commutateur 2960"]
    S2["SW2 - commutateur 2960"]
    P1["PC1 - VLAN 10<br/>192.168.10.10"]
    P2["PC2 - VLAN 20<br/>192.168.20.10"]
    P3["PC3 - VLAN 10<br/>192.168.10.11"]
    P4["PC4 - VLAN 20<br/>192.168.20.11"]
    R -->|"G0/0.10 et G0/0.20"| S1
    S1 -->|"trunk G0/2 - G0/1"| S2
    P1 ---|"access VLAN 10"| S1
    P2 ---|"access VLAN 20"| S1
    P3 ---|"access VLAN 10"| S2
    P4 ---|"access VLAN 20"| S2
```

## 2. Trajet d'un paquet du VLAN 10 vers le VLAN 20

```mermaid
flowchart TB
    A["PC1 émet vers 192.168.20.10"] --> B["ARP : passerelle 192.168.10.1"]
    B --> C["SW1 ajoute le tag VID 10 sur le trunk"]
    C --> D["R1 sous-interface G0/0.10 retire le tag"]
    D --> E["Table de routage : réseau 192.168.20.0 /24"]
    E --> F["R1 réencapsule avec le tag VID 20"]
    F --> G["SW1 retire le tag vers le port de PC2"]
    G --> H["PC2 reçoit le paquet"]
```

## 3. Échanges ARP et encapsulation

```mermaid
sequenceDiagram
    participant PC1 as PC1 VLAN 10
    participant SW1 as SW1
    participant R1 as R1 G0/0.10 et G0/0.20
    participant PC2 as PC2 VLAN 20
    PC1->>SW1: Trame non taguée vers la passerelle
    SW1->>R1: Trame taguée VID 10
    Note over R1: Décapsulation puis consultation de la table de routage
    R1->>SW1: Trame taguée VID 20
    Note over SW1: Retrait du tag avant le port d'accès
    SW1->>PC2: Trame non taguée
    PC2-->>R1: Réponse ICMP via la passerelle 192.168.20.1
    R1-->>PC1: Réponse ICMP via la passerelle 192.168.10.1
```

## 4. Lecture des schémas

- Les sous-interfaces du routeur n'existent que logiquement : une seule prise physique est utilisée.
- Le tag change à chaque sortie du routeur : `VID 10` à l'aller, `VID 20` au retour.
- L'adresse MAC de la passerelle est la même dans les deux VLAN, ce qui est normal en router-on-a-stick.
- `show vlans` sur R1 confirme l'association entre VID et sous-interface.

⚠️ Si le trunk entre R1 et SW1 n'autorise que le VLAN 10, la flèche `VID 20` du schéma 3 n'existe pas et le ping inter-VLAN échoue.
