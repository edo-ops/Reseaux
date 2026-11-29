# Schémas et diagrammes — TCP, UDP et ICMP

## 1. Handshake TCP à trois échanges

Le diagramme ci-dessous montre la synchronisation entre le client et le serveur avant le transfert d'une page HTTP. Les étiquettes sont en français pour faciliter la lecture du cours.

```mermaid
sequenceDiagram
    participant C as Client Packet Tracer
    participant R as Routeur Cisco IOS
    participant S as Serveur Packet Tracer
    C->>R: Segment SYN, port source éphémère vers port 80
    R->>S: Segment SYN transmis
    S-->>R: Segment SYN ACK avec numéro de séquence du serveur
    R-->>C: Segment SYN ACK transmis
    C->>R: Segment ACK de confirmation
    R->>S: Segment ACK transmis
    Note over C,S: Session ESTAB, les données HTTP peuvent circuler
    S-->>C: Données HTTP puis FIN ACK de fermeture
```

**Légende :** les flèches pleines représentent les segments émis par le client, les flèches en pointillés les segments revenant du serveur, et le routeur apparaît uniquement comme transmetteur.

## 2. Comportement du TTL et messages ICMP

Le schéma suivant représente le trajet d'un Echo Request dont le TTL est insuffisant pour atteindre la destination. Chaque routeur décrémente le TTL avant de transmettre le paquet.

```mermaid
flowchart LR
    PC["PC client<br/>TTL initial 2"] -->|"Echo Request ICMP type 8"| R1["Routeur R1<br/>TTL 1 après décrément"]
    R1 -->|"Paquet transmis"| R2["Routeur R2<br/>TTL 0 après décrément"]
    R2 -->|"ICMP type 11 TTL expiré"| R1
    R1 -->|"Message ICMP retour au client"| PC
    PC -->|"Nouvel Echo Request TTL 3"| R1
    R1 -->|"TTL 2"| R2
    R2 -->|"TTL 1, paquet livré"| SERVEUR["Serveur Packet Tracer<br/>Echo Reply ICMP type 0"]
```

**Légende :** les blocs rectangulaires sont les équipements du laboratoire Packet Tracer ; les étiquettes de flèches indiquent le type de message ICMP ou la valeur du TTL à chaque étape.

## 3. Répartition des protocoles observés

```mermaid
flowchart TD
    APP["Application du PC"] -->|"Pages web"| TCP["TCP port 80"]
    APP -->|"Résolution de nom"| UDP["UDP port 53"]
    APP -->|"Test de connectivité"| ICMP["ICMP type 8 et 0"]
    TCP --> IP["Datagramme IP"]
    UDP --> IP
    ICMP --> IP
    IP --> ROUTER["show ip traffic sur le routeur Cisco IOS"]
```

**Légende :** ce dernier diagramme résume les trois familles de trafic générées pendant le TP et le point d'observation CLI choisi pour les compter.
