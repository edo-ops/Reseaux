# 19. Schémas et diagrammes — filtrage avancé

## 1. Parcours décisionnel d'un paquet entrant sur le WAN

Chaque ACE est évaluée dans l'ordre. Dès qu'une correspondance est trouvée, l'action est appliquée et l'analyse s'arrête.

```mermaid
flowchart TD
    A[Paquet reçu sur Gi0/0] --> B{ACE 10 : source dans 10.0.0.0/8 ?}
    B -- oui --> C[Refuser et journaliser]
    B -- non --> D{ACE 20 : source dans 172.16.0.0/12 ?}
    D -- oui --> C
    D -- non --> E{ACE 60 : session TCP etablie vers le LAN ?}
    E -- oui --> F[Autoriser vers Gi0/1]
    E -- non --> G{ACE 80 : toute autre source ?}
    G -- oui --> H[Refuser et journaliser]
    C --> I[Compteur ACL et message SEC-6]
    H --> I
    F --> J[Transmission au LAN]
```

## 2. Traitement « first match » et carte implicite

```mermaid
sequenceDiagram
    participant P as Paquet entrant
    participant A as ACL WAN_IN
    participant R as Routeur R1
    P->>A: Lecture ACE 10 anti-spoof
    A-->>P: Aucune correspondance
    P->>A: Lecture ACE 20 anti-spoof
    A-->>P: Correspondance trouvée
    A->>R: Action deny et log
    R-->>P: Paquet abandonne
    Note over A,R: Les ACE 60 a 80 ne sont jamais evaluees pour ce paquet
```

Le `deny ip any any` implicite n'apparaît pas dans `show running-config` : il devient visible uniquement si l'administrateur écrit lui-même l'ACE finale, comme dans le TP.

## 3. Architecture zone-based firewall (aperçu)

Une zone rassemble des interfaces de confiance équivalente. Le zone-pair ne traite qu'un seul sens de circulation ; le retour est géré par l'état créé par l'action `inspect`.

```mermaid
flowchart LR
    PC[PC du LAN] --> GI1[Gi0/1 membre INSIDE]
    GI1 --> ZP[Zone-pair INSIDE vers OUTSIDE]
    ZP --> CM{Class-map type inspect}
    CM -- HTTP ou HTTPS --> IN[Action inspect : session etablie]
    CM -- autre trafic --> DR[Action drop log]
    IN --> GI0[Gi0/0 membre OUTSIDE]
    DR --> LOG[Journal de securite]
    GI0 --> WAN[Reseau externe]
```

⚠️ Pour le sens inverse, un second zone-pair `OUTSIDE` vers `INSIDE` est nécessaire si le trafic entrant doit être autorisé autrement que par les états existants. Le trafic entre interfaces d'une même zone échappe à la politique d'inspection.
