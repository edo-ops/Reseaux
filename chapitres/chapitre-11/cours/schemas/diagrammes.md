# Schémas — DHCP et DNS avec Cisco IOS et Packet Tracer

## 1. Topologie du TP : client, serveur DHCP et serveur DNS

```mermaid
graph LR
    PC1[PC1 - client DHCP] ---|"Fa0/10"| SW1[SW1 - 2960]
    SRV[Server-PT DNS - 192.168.10.53] ---|"Fa0/20"| SW1
    SW1 ---|"Fa0/1"| R1[R1 - pool DHCP - 192.168.10.1]
    R1 ---|"G0/1 - relais"| R2[R2 - VLAN 20 - 192.168.20.1]
    R2 --- PC2[PC2 - client DHCP distant]
```

R1 distribue les adresses du VLAN 10 et héberge le service DNS via le serveur Packet Tracer. R2 illustre le cas d'un client situé sur un autre segment : son interface `GigabitEthernet0/0` porte `ip helper-address 192.168.10.1`.

## 2. Séquence DORA et résolution DNS

```mermaid
sequenceDiagram
    participant PC as PC1 - client
    participant R1 as R1 - serveur DHCP
    participant DNS as Server-PT DNS
    PC->>R1: DHCP Discover - broadcast
    R1->>PC: DHCP Offer - 192.168.10.11
    PC->>R1: DHCP Request - broadcast
    R1->>PC: DHCP ACK - bail 7 jours
    Note over PC: Adresse, passerelle et DNS appris
    PC->>DNS: nslookup www.reseau.local
    DNS-->>PC: Réponse A - 192.168.10.80
    Note over PC: Nom résolu via le serveur DNS du pool
```

## 3. Chemin d'une requête relayée

```mermaid
graph TD
    A[PC2 envoie DHCP Discover] --> B[R2 reçoit le broadcast sur G0/0]
    B --> C[ip helper-address transforme en unicast]
    C --> D[R1 reçoit la demande pour 192.168.20.0/24]
    D --> E[R1 choisit le pool VLAN20]
    E --> F[Offre renvoyée via R2 vers PC2]
    F --> G[show ip dhcp binding affiche le bail]
```

## 4. Lecture synthétique

| Élément | Commande ou service | Résultat attendu |
|---|---|---|
| Attribution d'adresse | Pool IOS `VLAN10` | Bail `Automatic` dans la table |
| Distribution du DNS | `dns-server 192.168.10.53` | PC interroge le serveur PT |
| Relais | `ip helper-address 192.168.10.1` | Client distant servi malgré le broadcast |
| Cache du routeur | `show hosts` | Nom, adresse et date d'expiration |
