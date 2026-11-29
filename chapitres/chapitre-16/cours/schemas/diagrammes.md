# 16. Diagrammes — NAT et PAT

## 16.1 Parcours d'un paquet sortant traduit en PAT

```mermaid
flowchart LR
    A["PC du LAN<br/>192.168.10.20"] -->|"source 192.168.10.20:1035"| B["R1 Gi0/0<br/>interface inside"]
    B --> C{"ACL 1<br/>permit LAN ?"}
    C -->|"oui"| D["Table NAT<br/>inside global 203.0.113.1:1035"]
    C -->|"non"| E["Paquet non traduit<br/>acheminé tel quel"]
    D --> F["R1 Gi0/1<br/>interface outside"]
    F --> G["Routeur WAN<br/>203.0.113.2"]
    G --> H["Serveur Internet<br/>198.51.100.10"]
```

Le port source est conservé ou réécrit selon la disponibilité : c'est le couple adresse publique et port qui distingue chaque session dans la table `show ip nat translations`.

## 16.2 Publication HTTP du serveur interne

```mermaid
sequenceDiagram
    participant C as Client Internet
    participant R as R1 NAT
    participant S as Serveur PT interne
    C->>R: requête vers 203.0.113.1 port 8080
    R->>R: traduction statique TCP 8080 vers 80
    R->>S: requête vers 192.168.10.10 port 80
    S-->>R: réponse HTTP source 192.168.10.10:80
    R-->>C: réponse source 203.0.113.1:8080
```

⚠️ La règle statique doit rester active en permanence : contrairement au PAT, elle accepte une connexion initiée depuis Internet.

## 16.3 Décision de traduction selon l'origine

```mermaid
flowchart TD
    D["Paquet reçu sur une interface"] --> E{"Interface inside ?"}
    E -->|"oui"| F{"Correspond à l'ACL de traduction ?"}
    F -->|"oui"| G["Créer ou réutiliser une entrée NAT"]
    F -->|"non"| H["Laisser le paquet sans traduction"]
    E -->|"non, interface outside"| I{"Entrée inverse existante ?"}
    I -->|"oui"| J["Traduire la destination et router vers le LAN"]
    I -->|"non"| K["Refuser ou transmettre sans traduction"]
```

Cette logique résume pourquoi une session PAT ne peut démarrer que depuis l'intérieur, alors qu'une traduction statique fonctionne dans les deux sens.
