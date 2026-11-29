# Topologie du TP-01

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1[PC1 - 192.168.10.10] ---|Fa0/1| SW1[SW1 - 2960]
    SW1 ---|G0/1| R1[R1 - 2911]
    R1 ---|G0/1 - 10.0.12.1/30| Lien([Lien WAN 10.0.12.0/30])
    Lien ---|G0/0 - 10.0.12.2/30| R2[R2 - 2911]
    R2 ---|G0/1| SW2[SW2 - 2960]
    SW2 ---|Fa0/1| PC2[PC2 - 192.168.20.10]
    R1 -.->|service-policy output PM_WAN_QOS| Q[File prioritaire DSCP EF]
```

## Équipements

| Équipement | Modèle Packet Tracer | Interfaces utilisées | Adresse principale | Rôle |
| --- | --- | --- | --- | --- |
| R1 | Routeur 2911 | `GigabitEthernet0/0`, `GigabitEthernet0/1` | `192.168.10.1` \| `10.0.12.1` | Marquage en entrée, priorisation en sortie |
| R2 | Routeur 2911 | `GigabitEthernet0/0`, `GigabitEthernet0/1` | `10.0.12.2` \| `192.168.20.1` | Réception du trafic, route vers le LAN 1 |
| SW1 | Switch 2960 | `Fa0/1`, `GigabitEthernet0/1` | Non routé (VLAN 1) | Extension du LAN 1 |
| SW2 | Switch 2960 | `Fa0/1`, `GigabitEthernet0/1` | Non routé (VLAN 1) | Extension du LAN 2 |
| PC1 | PC générique | `FastEthernet0` | `192.168.10.10` | Source du trafic à marquer `EF` |
| PC2 | PC générique | `FastEthernet0` | `192.168.20.10` | Destination du trafic |

## Remarques de câblage

- Utiliser des câbles **copper straight-through** entre PC et switch, et entre switch et routeur.
- Le lien direct R1–R2 utilise le même type de câble dans Packet Tracer (les ports se règlent automatiquement en `auto`).
- Attendre que les voyants des ports passent au vert avant de lancer les tests `ping`.

⚠️ Le support QoS est partiel dans Packet Tracer : la topologie et les configurations sont fidèles à IOS, mais les compteurs de la file de priorité ne reflètent pas nécessairement le trafic simulé.
