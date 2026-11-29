# Schémas — Tables de routage et routes statiques

## 1. Topologie du TP : trois routeurs et trois LAN

```mermaid
graph LR
    PC1[PC1 - 192.168.10.10] ---|"G0/0"| R1[R1 - 10.0.12.1]
    R1 ---|"10.0.12.0/30"| R2[R2 - 10.0.12.2 et 10.0.23.1]
    R2 ---|"10.0.23.0/30"| R3[R3 - 10.0.23.2]
    R2 ---|"G0/2"| PC2[PC2 - 192.168.20.10]
    R3 ---|"G0/1"| PC3[PC3 - 192.168.30.10]
```

Chaque lien entre routeurs est un `/30`. R2 possède trois interfaces : deux vers ses voisins et une vers son LAN. R1 et R3 n'ont qu'une route par défaut ou des routes statiques ciblées vers les réseaux éloignés.

## 2. Décision de routage dans la table

```mermaid
flowchart TD
    A[Paquet reçu avec une destination] --> B{Préfixe le plus long trouvé ?}
    B -->|Oui| C{Plusieurs sources pour ce préfixe ?}
    B -->|Non| D{Route par défaut existe ?}
    D -->|Oui| E[Envoi via le next-hop par défaut]
    D -->|Non| F[Paquet abandonné]
    C -->|Oui| G[Choisir la plus petite distance administrative]
    C -->|Non| H[Choisir la plus petite métrique]
    G --> I[Résoudre le next-hop en ARP]
    H --> I
    E --> I
    I --> J[Transmission sur l'interface de sortie]
```

## 3. Parcours d'un paquet de PC1 vers PC3

```mermaid
sequenceDiagram
    participant A as PC1 - 192.168.10.10
    participant R1 as R1
    participant R2 as R2
    participant R3 as R3
    participant C as PC3 - 192.168.30.10
    A->>R1: Trame vers 192.168.30.10 via passerelle 192.168.10.1
    Note over R1: Route S vers 192.168.30.0/24 via 10.0.12.2
    R1->>R2: Paquet via 10.0.12.2
    Note over R2: Route S vers 192.168.30.0/24 via 10.0.23.2
    R2->>R3: Paquet via 10.0.23.2
    Note over R3: Réseau 192.168.30.0/24 connecté
    R3->>C: Trame Ethernet sur le LAN
    C-->>A: Réponse ICMP avec route de retour
```

## 4. Lecture synthétique

| Commande | Information attendue |
|---|---|
| `show ip route` | Codes `C`, `L`, `S` et mentions `via` |
| `show ip route 192.168.30.0` | Préfixe retenu et next-hop |
| `traceroute 192.168.30.10` | R1 puis R2 puis R3 |
| `show arp` | Adresse MAC du prochain saut |
