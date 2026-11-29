# VLAN et trunk 802.1Q — schémas et diagrammes

## 1. Cheminement d'une trame du VLAN 10

Le schéma suivant montre l'insertion puis la suppression du tag 802.1Q entre deux postes du même VLAN.

```mermaid
flowchart LR
    A["PC1 - VLAN 10<br/>192.168.10.10"] -->|"trame sans tag"| B["SW1<br/>port G0/2 en access"]
    B -->|"ajout du tag VID 10"| C["Lien trunk 802.1Q<br/>SW1 G0/1 - SW2 G0/1"]
    C -->|"trame taguée VID 10"| D["SW2<br/>port G0/1 en trunk"]
    D -->|"retrait du tag"| E["PC3 - VLAN 10<br/>192.168.10.11"]
```

## 2. Segmentation des domaines de diffusion

Deux VLAN distincts partagent le même trunk mais restent isolés en couche 2 : aucune broadcast du VLAN 10 n'atteint le VLAN 20.

```mermaid
flowchart TB
    subgraph G10["VLAN 10 - Comptabilite"]
        P1["PC1 192.168.10.10"]
        P3["PC3 192.168.10.11"]
    end
    subgraph G20["VLAN 20 - Technique"]
        P2["PC2 192.168.20.10"]
        P4["PC4 192.168.20.11"]
    end
    S1["SW1"]
    S2["SW2"]
    P1 --- S1
    P2 --- S1
    P3 --- S2
    P4 --- S2
    S1 ==>|"trunk : VLAN 10 et 20 tagués"| S2
```

## 3. Transaction détaillée sur le trunk

```mermaid
sequenceDiagram
    participant PC1 as PC1 VLAN 10
    participant SW1 as SW1
    participant SW2 as SW2
    participant PC3 as PC3 VLAN 10
    PC1->>SW1: Trame Ethernet sans tag
    Note over SW1: Apprentissage MAC source dans le VLAN 10
    SW1->>SW2: Trame avec tag 802.1Q VID 10
    Note over SW2: Lecture du VID puis retrait du tag
    SW2->>PC3: Trame Ethernet sans tag
    PC3-->>PC1: Réponse ARP ou ICMP sur le même chemin
```

## 4. Lecture du schéma

- Les traits pleins représentent les liens physiques du TP.
- Les flèches épaisses représentent le lien trunk entre SW1 et SW2.
- Les trames circulant sur le trunk portent le VID ; elles sont non taguées sur les ports d'accès.
- Le VLAN natif est la seule exception : il traverse le trunk sans tag.

⚠️ Si le VLAN natif diffère aux deux extrémités, les trames non taguées sont attribuées à un mauvais VLAN et le schéma 1 ne fonctionne plus pour ce VLAN.
