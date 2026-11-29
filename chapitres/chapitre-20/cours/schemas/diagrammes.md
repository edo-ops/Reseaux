# 20. Schémas et diagrammes — VPN GRE et IPsec

## 1. Topologie physique et tunnel logique

Le réseau intermédiaire ne connaît que les adresses publiques des routeurs : le trafic des LAN est transporté dans l'en-tête externe du tunnel.

```mermaid
flowchart LR
    PC1[PC site 1 192.168.1.10] --> SW1[Commutateur S1]
    SW1 --> R1[R1 203.0.113.1]
    R1 -->|Lien public| ISP[Routeur ISP]
    ISP -->|Lien public| R2[R2 198.51.100.2]
    R2 --> SW2[Commutateur S2]
    SW2 --> PC2[PC site 2 192.168.2.10]
    R1 -. Tunnel GRE 172.16.12.0/30 protege par IPsec .-> R2
```

## 2. Négociation ISAKMP et IPsec

```mermaid
sequenceDiagram
    participant A as R1 initiateur
    participant B as R2 repondeur
    A->>B: Phase 1 : proposition AES, SHA, pre-share, group 2
    B-->>A: Proposition acceptee et nonce
    A->>B: Echange de cles DH et authentification
    B-->>A: SA ISAKMP etablie, etat QM_IDLE
    Note over A,B: Premier paquet GRE dans l'ACL interessante
    A->>B: Phase 2 : transform-set et selecteurs de trafic
    B-->>A: SA IPsec accepttee avec SPI et lifetime
    A->>B: Donnees chiffrees ESP avec compteur
    B-->>A: Donnees chiffrees ESP en retour
```

`QM_IDLE` est l'état à viser pour la phase 1. La phase 2 crée deux SA unidirectionnelles, une par sens de trafic.

## 3. Encapsulation d'un paquet du site 1

```mermaid
flowchart TD
    P[Paquet LAN 192.168.1.10 vers 192.168.2.10] --> R[Routage vers Tunnel0 sur R1]
    R --> G[Ajout en-tete GRE 24 octets]
    G --> C{ACL ACL_VPN correspondante ?}
    C -- non --> D[Envoi en clair vers ISP]
    C -- oui --> E[Chiffrement ESP et ajout IP externe]
    E --> F[Envoi vers 198.51.100.2]
    F --> V[Decapsulation sur R2 puis routage vers S2]
```

⚠️ Le paquet en clair sur le lien entre R1 et l'ISP n'existe que si l'ACL intéressante est mal définie. La vérification `show crypto ipsec sa` doit montrer des compteurs `encaps` et `decaps` croissants des deux côtés.
