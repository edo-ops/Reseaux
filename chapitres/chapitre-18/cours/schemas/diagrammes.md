# 18. Diagrammes — sécurité de base et SSH

## 18.1 Établissement d'une session SSH

```mermaid
sequenceDiagram
    participant P as PC Packet Tracer
    participant R as R1 Cisco IOS
    P->>R: demande SSH vers 192.168.10.1
    R-->>P: clé publique RSA et version 2.0
    P->>R: credentials admin chiffrés
    R->>R: login local et username secret
    R-->>P: session chiffrée ouverte
    P->>R: enable secret pour passer en mode privilégié
```

⚠️ Telnet n'offre aucune de ces étapes de chiffrement : les identifiants circulent en clair.

## 18.2 Trajet du trafic et exposition CDP

```mermaid
flowchart LR
    PC["PC Packet Tracer<br/>192.168.10.10"] ---|"Gi0/0<br/>no cdp enable<br/>SSH autorisé"| R1["R1 2911<br/>192.168.10.1"]
    R1 ---|"Gi0/1<br/>CDP conservé si voisin Cisco de confiance"| R2["Routeur Cisco voisin"]
```

## 18.3 Décision d'authentification sur les lignes VTY

```mermaid
flowchart TD
    A["Connexion distante reçue"] --> B{"Protocole autorisé ?"}
    B -->|"Telnet"| C["Refus : transport input ssh"]
    B -->|"SSH"| D{"Compte local valide ?"}
    D -->|"non"| E["Échec compté par login block-for"]
    D -->|"oui"| F["Session VTY ouverte"]
    F --> G{"enable secret fourni ?"}
    G -->|"oui"| H["Mode privilégié R1#"]
    G -->|"non"| I["Mode utilisateur R1>"]
```

`show users` affiche la session VTY active, tandis que `show ip ssh` indique la version, les délais et les compteurs d'authentification.
