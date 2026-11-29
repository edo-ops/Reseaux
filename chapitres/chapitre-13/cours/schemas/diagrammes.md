# 13. Schémas et diagrammes : RIP et EIGRP

## 13.1 Propagation d'une mise à jour à vecteur distance

```mermaid
flowchart LR
    A["R1 connaît 192.168.30.0/24"] -->|"update à 30 s"| B["R2 reçoit la route à 1 saut"]
    B -->|"split horizon"| A
    B -->|"publication à 2 sauts"| C["R3 reçoit la route à 2 sauts"]
    C -->|"poison reverse, métrique 16"| B
    B --> D["Table de routage R2"]
```

Le split horizon interdit de renvoyer vers R1 une route apprise de R1. Le poison reverse l'autorise explicitement avec une métrique infinie pour accélérer la convergence.

## 13.2 Topologie du TP et métriques vues par R1

```mermaid
flowchart LR
    PC1["PC1 - 192.168.10.10"] ---|"LAN A"| R1["R1"]
    R1 ---|"10.0.12.0/30 - série DCE"| R2["R2"]
    R2 ---|"10.0.23.0/30 - série DCE"| R3["R3"]
    R2 ---|"LAN B - 192.168.20.0/24"| PC2["PC2"]
    R3 ---|"LAN C - 192.168.30.0/24"| PC3["PC3"]
```

Avec RIP, R1 voit le LAN C à 2 sauts. Avec EIGRP, R1 calcule une FD à partir de la bande passante minimale (64 kbit/s sur les liaisons série) et du délai cumulé.

## 13.3 Chronologie d'une convergence après coupure

```mermaid
sequenceDiagram
    participant R1 as R1
    participant R2 as R2
    participant R3 as R3

    R2->>R1: EIGRP hello toutes les 5 s
    R2->>R3: EIGRP hello toutes les 5 s
    Note over R2,R3: Coupure du lien série R2-R3
    R2->>R1: update déclenché, route retirée
    R1->>R2: acknowledgement
    Note over R1,R3: RIP attendrait 180 s avant invalid
```

La différence de délai de convergence est le principal critère de comparaison observé pendant le TP.
