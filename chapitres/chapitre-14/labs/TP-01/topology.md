# TP-01 : topologie

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1["PC1<br/>192.168.10.10"] --- SW1["SW1"]
    SW1 ---|"G0/0"| R1["R1 2911<br/>router-id 1.1.1.1"]
    R1 ---|"G0/1 - 10.0.12.0/30"| R2["R2 2911<br/>router-id 2.2.2.2"]
    R2 ---|"G0/1 - 10.0.23.0/30"| R3["R3 2911<br/>router-id 3.3.3.3"]
    R2 --- LO["Loopback0<br/>2.2.2.2/32"]
    R3 ---|"G0/1"| SW3["SW3"]
    SW3 --- PC3["PC3<br/>192.168.30.10"]
```

## Équipements

| Équipement | Modèle Packet Tracer | Rôle | Interfaces utilisées |
| --- | --- | --- | --- |
| R1 | Routeur 2911 | Routeur LAN A, priorité DR 10 sur le lien vers R2 | G0/0, G0/1 |
| R2 | Routeur 2911 | Routeur central, priorité 5 vers R1 et 10 vers R3 | G0/0, G0/1, Loopback0 |
| R3 | Routeur 2911 | Routeur LAN C, priorité DR 5 sur le lien vers R2 | G0/0, G0/1 |
| SW1, SW3 | Switch 2960 | Accès des PC aux LAN | FastEthernet0/1 à 0/3 |
| PC1, PC3 | PC générique | Hôtes de test | FastEthernet0 |

## Rôles DR et BDR attendus

| Segment | DR | BDR | Justification |
| --- | --- | --- | --- |
| 10.0.12.0/30 | R1 (priorité 10) | R2 (priorité 5) | Priorité la plus haute |
| 10.0.23.0/30 | R2 (priorité 10) | R3 (priorité 5) | Priorité la plus haute |
| LAN A et LAN C | Aucun, interfaces passives | Aucun | `passive-interface` empêche les hello |

⚠️ L'élection DR/BDR n'est pas préemptive : si R1 démarre après R2 sur le premier segment, R2 reste DR. Redémarrer le processus OSPF ou les interfaces pour retrouver le résultat attendu.
