# TP-01 — Topologie du filtrage entrant

## Schéma Packet Tracer

```mermaid
flowchart LR
    PCINT[PC-LAN 192.168.10.10] -->|Fa0/2| SW[Commutateur S1]
    SW -->|Fa0/1| GI1[R1 Gi0/1 192.168.10.1]
    GI1 --> R1[Routeur R1 avec ACL WAN_IN]
    R1 -->|Gi0/0 203.0.113.1| PCEXT[PC-EXT 203.0.113.2]
    R1 -. ACL appliquee en entree .-> GI0[Interface Gi0/0]
```

Le trafic de `PC-LAN` vers `PC-EXT` sort par `Gi0/1` puis par `Gi0/0` sans être contrôlé par l'ACL. Le trafic inverse entre par `Gi0/0` et est confronté à `WAN_IN` avant toute décision de routage.

## Équipements et rôles

| Rôle | Équipement Packet Tracer | Modèle conseillé | Interface utilisée | Câble |
|---|---|---|---|---|
| Routeur filtrant | R1 | 2911 | Gi0/0 et Gi0/1 | Copper Straight-Through |
| Commutateur d'accès | S1 | 2960 | Fa0/1 et Fa0/2 | Copper Straight-Through |
| Poste interne | PC-LAN | PC-PT | FastEthernet0 | Copper Straight-Through |
| Poste externe | PC-EXT | PC-PT | FastEthernet0 | Copper Straight-Through |

## Détail des liaisons

| Liaison | Extrémité A | Extrémité B | Réseau traversé |
|---|---|---|---|
| LAN | R1 Gi0/1 | S1 Fa0/1 | 192.168.10.0/24 |
| Accès poste | S1 Fa0/2 | PC-LAN Fa0 | 192.168.10.0/24 |
| WAN simulé | R1 Gi0/0 | PC-EXT Fa0 | 203.0.113.0/30 |

⚠️ Le lien WAN est volontairement direct entre R1 et `PC-EXT` : Packet Tracer permet ainsi de modifier l'adresse source du poste externe et de simuler une usurpation sans équipement supplémentaire.

Le plan d'adressage détaillé et les wildcards correspondants sont donnés dans [addressing.md](addressing.md). La configuration complète à importer est fournie dans [running-config.txt](configurations/running-config.txt).
