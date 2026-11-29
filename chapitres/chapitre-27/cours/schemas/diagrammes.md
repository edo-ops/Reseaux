# Diagrammes — Méthodologie de dépannage et documentation

## 1. Les six étapes du dépannage

```mermaid
flowchart TD
    A["1. Delimiter : qui, quand, quel service"] --> B["2. Observer couche 1 et 2"]
    B --> C{"Lien et VLAN conformes ?"}
    C -->|"non"| Z["Corriger couche 1 ou 2"]
    C -->|"oui"| D["3. Verifier couche 3 : adresses et routes"]
    D --> E{"ping et traceroute OK ?"}
    E -->|"non"| Y["Corriger une route ou la passerelle"]
    E -->|"oui"| F["4. Tester les services applicatifs"]
    F --> G{"Service accessible ?"}
    G -->|"non"| X["5. Controler la securite et les ACL"]
    G -->|"oui"| H["6. Corriger une variable et documenter"]
    X --> H
    Z --> H
    Y --> H
    H --> I["Journal d'incident, plan d'adressage, diagramme"]
```

## 2. Chemin de diagnostic d'une panne de trunk

```mermaid
sequenceDiagram
    participant U as Utilisateur PC2
    participant S2 as SW2
    participant S1 as SW1
    participant O as Administrateur
    U->>S2: ping PC1 dans VLAN 10
    S2-->>U: aucun retour
    O->>S2: show ip interface brief
    S2-->>O: g0/1 up/up
    O->>S2: show vlan brief et show interfaces trunk
    S2-->>O: VLAN 10 absent des VLAN autorises
    O->>S1: switchport trunk allowed vlan add 10
    S1-->>O: configuration appliquee
    U->>S2: ping PC1
    S2-->>U: cinq reponses
    O->>O: journal d'incident et sauvegarde IOS
```

## 3. Livrables et circulation de l'information

```mermaid
flowchart LR
    I["Incident signale"] --> J["Journal d'incident"]
    J --> P["Plan d'adressage a jour"]
    J --> D["Diagramme de topologie"]
    P --> T["Diagnostic reproductible"]
    D --> T
    T --> C["Correctif IOS unique"]
    C --> V["Verification ping et traceroute"]
    V --> A["Archive de configuration"]
```
