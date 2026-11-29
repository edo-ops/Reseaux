# Schémas — EtherChannel et agrégation de liens

## 1. Topologie du TP : deux membres LACP

```mermaid
graph LR
    PC1[PC1 - VLAN 10 - 192.168.10.11] --- SW1[SW1 - 2960]
    SW1 ---|"Fa0/1 vers Fa0/1 : membre 1"| SW2[SW2 - 2960]
    SW1 ---|"Fa0/2 vers Fa0/2 : membre 2"| SW2
    SW2 --- PC2[PC2 - VLAN 10 - 192.168.10.12]
    SW1 --- PO1[Port-channel 1 : trunk VLAN 10 et 99]
    SW2 --- PO1
```

Le trunk logique `Port-channel 1` transporte le VLAN 10 des utilisateurs et le VLAN 99 de gestion. STP ne voit qu'un seul port entre SW1 et SW2 : les deux câbles sont donc tous deux utilisables.

## 2. Négociation LACP et coupure d'un membre

```mermaid
sequenceDiagram
    participant SW1 as SW1 - mode active
    participant SW2 as SW2 - mode active
    SW1->>SW2: PDU LACP sur Fa0/1 - acteur SW1
    SW2->>SW1: PDU LACP sur Fa0/1 - acteur SW2
    SW1->>SW2: PDU LACP sur Fa0/2 - acteur SW1
    SW2->>SW1: PDU LACP sur Fa0/2 - acteur SW2
    Note over SW1,SW2: Paramètres cohérents : les deux ports passent In Bundle
    SW1->>SW2: Trafic réparti sur Fa0/1 et Fa0/2
    Note over SW1: Coupure du câble Fa0/2
    SW2--xSW1: Plus aucun PDU sur Fa0/2
    Note over SW1,SW2: Fa0/2 retiré du canal, Fa0/1 continue
    SW1->>SW2: Tout le trafic passe sur Fa0/1
```

## 3. États d'un membre et interactions

```mermaid
stateDiagram-v2
    [*] --> Selected : PDU LACP reçu et configuration cohérente
    Selected --> InBundle : Port retenu parmi les 8 actifs
    Selected --> Standby : Plus de 8 ports disponibles
    InBundle --> Selected : Coupure du lien membre
    Standby --> InBundle : Libération d'une place active
    Selected --> Suspended : Vitesse, duplex ou VLAN différent
    Suspended --> Selected : Configuration alignée
    InBundle --> [*] : channel-group supprimé
```

## 4. Lecture synthétique

| Élément | Ce qu'il faut retenir |
|---|---|
| Lien logique | `Port-channel 1` vu par STP et par la couche 3 |
| Membres | `FastEthernet0/1` et `FastEthernet0/2` en mode `active` |
| Hachage | `src-dst-ip`, répartition par flot |
| Coupure | Continuité du trafic sans recalcul STP |
