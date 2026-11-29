# Diagrammes — Modèles de configuration, archivage et cohérence

## 1. Cycle de vie d'une configuration versionnée

```mermaid
flowchart TD
    A["Modèle commenté de référence"] -->|"adaptation au site"| B["Configuration candidate"]
    B -->|"contrôle coherence"| C{"Differences comprises ?"}
    C -->|"non"| A
    C -->|"oui"| D["Application sur running-config"]
    D -->|"archive config"| E["Snapshot R1-1"]
    E -->|"modification"| F["Snapshot R1-2"]
    F -->|"show archive config differences"| G["Lecture des differences"]
    G -->|"retour arriere"| H["configure replace flash:R1-1"]
    H --> I["Configuration restauree"]
    D -->|"copy running-config startup-config"| J["startup-config persistante"]
```

## 2. Journal des changements et traçabilité

```mermaid
sequenceDiagram
    participant O as Administrateur
    participant R as Routeur R1
    participant A as Archive flash
    participant J as Journal log config
    O->>R: archive / log config / logging enable
    O->>R: configure terminal
    O->>R: interface loopback 0
    R->>J: index 1 - admin@vty0 - interface loopback 0
    O->>R: ip address 172.16.255.1 255.255.255.255
    R->>J: index 2 - admin@vty0 - ip address
    O->>R: end
    O->>R: archive config
    R->>A: ecriture de R1-3
    O->>R: show archive log config all
    R-->>O: liste des commandes journalisees
```

## 3. Fusion ou remplacement : deux comportements distincts

```mermaid
flowchart LR
    V["Version archivée R1-1"] --> C["Configuration courante R1-3"]
    C -->|"copy flash:R1-1 running-config"| M["Fusion : lignes supplementaires conservees"]
    C -->|"configure replace flash:R1-1"| P["Remplacement : configuration identique a R1-1"]
    M --> W["Risque de divergence"]
    P --> X["Restauration complete"]
```

⚠️ Dans Packet Tracer, la commande `configure replace` n'est pas toujours prise en charge selon les modèles d'équipement : le TP propose une procédure de remplacement équivalente fondée sur `copy` et la comparaison des sections.
