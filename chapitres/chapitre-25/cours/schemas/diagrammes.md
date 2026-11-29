# Diagrammes — Administration IOS avancée

## 1. Imbrication des modes IOS

```mermaid
flowchart TD
    A["Invite utilisateur Routeur>"] -->|enable| B["EXEC privilégié Routeur#"]
    B -->|disable| A
    B -->|configure terminal| C["Configuration globale Routeur(config)#"]
    C -->|interface g0/0| D["Configuration d'interface Routeur(config-if)#"]
    C -->|line vty 0 4| E["Configuration de ligne Routeur(config-line)#"]
    C -->|router ospf 1| F["Configuration de routage Routeur(config-router)#"]
    D -->|exit| C
    E -->|exit| C
    F -->|exit| C
    C -->|end| B
    B -->|show version| G["Observation de l'état système"]
    B -->|copy running-config startup-config| H["Persistance en NVRAM"]
```

## 2. Sources d'information pour l'administration

```mermaid
flowchart LR
    T["Technicien sur la console"] --> Q["Point d'interrogation et filtres"]
    Q --> V["show version et show inventory"]
    Q --> P["show processes cpu et show memory statistics"]
    Q --> N["show cdp neighbors et show lldp neighbors"]
    V --> D["Décision d'exploitation"]
    P --> D
    N --> D
    D --> S["copy running-config startup-config"]
    D --> R["show tech-support pour le support"]
```

## 3. Cycle de vie d'une configuration

```mermaid
sequenceDiagram
    participant O as Opérateur
    participant R as Routeur R1
    participant N as NVRAM
    O->>R: configure terminal
    O->>R: modification en running-config
    O->>R: show running-config avec filtre section interface
    R-->>O: bloc de configuration modifié
    O->>R: copy running-config startup-config
    R->>N: écriture de startup-config
    O->>R: reload
    R->>N: lecture de startup-config au démarrage
    N-->>R: configuration restaurée
    R-->>O: invite EXEC privilégié disponible
```
