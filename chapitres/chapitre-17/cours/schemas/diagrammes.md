# 17. Diagrammes — ACL standards et étendues

## 17.1 Traitement séquentiel d'une ACL

```mermaid
flowchart TD
    A["Paquet arrivant sur l'interface"] --> B{"Ligne 1 correspond ?"}
    B -->|"oui"| C["permit : paquet transmis"]
    B -->|"non"| D{"Ligne 2 correspond ?"}
    D -->|"oui"| E["deny : paquet rejeté"]
    D -->|"non"| F{"Autre ligne correspond ?"}
    F -->|"oui"| G["Appliquer permit ou deny de cette ligne"]
    F -->|"non"| H["Deny implicite : paquet rejeté"]
```

L'exécution s'arrête dès la première correspondance : une ligne `deny ip any any` placée en tête rend toutes les lignes suivantes inutiles.

## 17.2 Emplacement de l'ACL et sens d'application

```mermaid
flowchart LR
    PC["PC-LAN<br/>192.168.10.10"] -->|"trafic entrant"| GI0["R1 Gi0/0<br/>ip access-group LAN-POLICY in"]
    GI0 --> ROUTAGE["Table de routage R1"]
    ROUTAGE -->|"trafic sortant"| GI1["R1 Gi0/1<br/>ip access-group ANTI-SPOOF in"]
    GI1 --> R2["R2"]
    R2 --> SRV["SRV-EXT<br/>198.51.100.10"]
```

⚠️ L'ACL `LAN-POLICY` contrôle uniquement les paquets qui entrent par `Gi0/0` ; l'ACL `ANTI-SPOOF` contrôle les paquets entrant par `Gi0/1` depuis le réseau externe.

## 17.3 Choix entre ACL standard et étendue

```mermaid
flowchart TD
    Q["Quel critère faut-il filtrer ?"] --> S{"Adresse source uniquement ?"}
    S -->|"oui"| T["ACL standard<br/>1-99 ou 1300-1999"]
    S -->|"non"| U{"Protocole ou port aussi ?"}
    U -->|"oui"| V["ACL étendue<br/>100-199 ou 2000-2699"]
    T --> W["À placer près de la destination"]
    V --> X["À placer près de la source"]
```
