# STP et RSTP — schémas et diagrammes

## 1. Triangle redondé et port bloqué

SW1 est la racine (priorité 4096), SW2 a la priorité 8192 et SW3 laisse la priorité par défaut (32768). Sur le segment SW2-SW3, le port de SW3 est alternate : il reste en discarding tant que les autres liens sont actifs.

```mermaid
flowchart TB
    SW1["SW1 - ROOT<br/>priorité 4096"]
    SW2["SW2 - priorité 8192"]
    SW3["SW3 - priorité 32768"]
    SW1 ---|"G0/1 - G0/1<br/>designated / root"| SW2
    SW2 ---|"G0/2 - G0/2<br/>designated / alternate"| SW3
    SW3 ---|"G0/1 - G0/2<br/>root / designated"| SW1
```

## 2. Élection du root bridge

Le Bridge ID le plus faible est comparé en premier par la priorité, puis par l'adresse MAC si les priorités sont identiques.

```mermaid
flowchart TD
    A["Réception de BPDU sur un segment"] --> B["Comparer les Bridge ID annoncés"]
    B --> C{"Priorité la plus faible ?"}
    C -->|"SW1 : 4096"| D["SW1 devient root bridge"]
    C -->|"Égalité"| E["Comparer l'adresse MAC"]
    E --> F["MAC la plus faible devient root"]
    D --> G["Élection du root port sur chaque commutateur"]
    F --> G
    G --> H["Désignation des ports et blocage du port redondant"]
```

## 3. Bascule après coupure du lien SW1-SW2

```mermaid
sequenceDiagram
    participant SW1 as SW1 racine
    participant SW2 as SW2
    participant SW3 as SW3
    Note over SW3: G0/2 vers SW2 est alternate - discarding
    SW1--xSW2: Coupure du lien G0/1 - G0/1
    SW3->>SW3: Port alternate G0/2 élu root port
    SW3->>SW2: Passage en forwarding et annonce BPDU
    SW2->>SW3: Nouveau root port via SW3
    Note over SW2,SW3: Le trafic PC2 vers PC1 passe par SW3 puis SW1
```

## 4. Transition d'un port RSTP

```mermaid
stateDiagram-v2
    [*] --> Discarding
    Discarding --> Learning: Négociation réussie
    Learning --> Forwarding: Apprentissage MAC terminé
    Forwarding --> Discarding: Perte du lien ou BPDUs supérieurs
    Discarding --> [*]: Port désactivé
```

## 5. Lecture des schémas

- Les liens du triangle sont physiquement actifs, mais un seul chemin logique est utilisé à la fois.
- Le port alternate reçoit des BPDU : il n'est pas « éteint », il est seulement empêché de transférer des trames utilisateur.
- Après coupure, le chemin SW2 - SW3 - SW1 prend le relais sans créer de boucle.
- En 802.1D, le passage `discarding` vers `forwarding` attend les temporiseurs ; en RSTP, il est rapide.

⚠️ Si `show spanning-tree` affiche deux ports `FWD` sur le même segment, il y a boucle : vérifiez immédiatement le mode STP et les priorités.
