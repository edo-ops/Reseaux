# Schémas — Haute disponibilité HSRP et VRRP

## Diagramme 1 : passerelle virtuelle vue des postes

```mermaid
flowchart TD
    PC[PC - passerelle 192.168.10.254] -->|trame vers la MAC virtuelle| SW[SW1 - VLAN 1]
    SW --> R1[R1 - adresse 192.168.10.1]
    SW -.->|si R1 tombe| R2[R2 - adresse 192.168.10.2]
    R1 --> VIP[IP virtuelle 192.168.10.254]
    R2 --> VIP
    VIP --> WAN[Accès au réseau externe]
```

Le PC garde toujours la même passerelle : seule change la machine qui porte la MAC virtuelle associée à cette adresse.

## Diagramme 2 : états HSRP et bascule

```mermaid
stateDiagram-v2
    [*] --> Listen : mise en service de l'interface
    Listen --> Standby : priorité inférieure à l'actif
    Listen --> Active : priorité la plus élevée
    Standby --> Active : plus de hello de l'actif
    Active --> Standby : preempt d'un routeur plus prioritaire
    Active --> Listen : shutdown ou perte de l'interface
    Active --> Standby : track réduit la priorité
```

La transition `Standby` vers `Active` est celle que l'on observe pendant le TP après la commande `shutdown` sur R1.

## Diagramme 3 : séquence de bascule

```mermaid
sequenceDiagram
    participant PC as PC 192.168.10.10
    participant R1 as R1 Active
    participant R2 as R2 Standby
    PC->>R1: Trafic vers la MAC virtuelle
    Note over R1: shutdown du lien WAN
    R1->>R2: Arrêt des messages hello
    R2->>R2: Expiration du timer hold
    R2->>PC: Réponse ARP avec la MAC virtuelle
    PC->>R2: Trafic repris sans changer de passerelle
```

⚠️ Dans Cisco Packet Tracer, la bascule HSRP est simulée mais les temporisations et la mise à jour du cache ARP peuvent être approximatives : prévoyez quelques secondes d'attente après `shutdown` avant de relancer le `ping`.
