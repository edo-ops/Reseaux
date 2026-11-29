# Topologie du TP-01

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC["PC-PT\n10.10.1.10/24\npasserelle 10.10.1.1"] -->|"Fa0"| SW1["SW1\n3560-24PS\ng0/1 : 10.10.1.2/24"]
    SW1 -->|"g0/1 vers g0/0"| R1["R1\n2911\ng0/0 : 10.10.1.1/24\nLoopback0 : 172.16.255.1/32"]
    R1 -->|"flash:configs/R1-1, R1-2"| ARCH["Archive de configuration"]
    PC -.->|"Console"| R1
```

## Équipements et rôles

| Équipement | Modèle Packet Tracer | Interface / port | Adresse | Rôle |
|---|---|---|---|---|
| R1 | Routeur 2911 | `GigabitEthernet0/0` | 10.10.1.1/24 | LAN et source des snapshots |
| R1 | Routeur 2911 | `Loopback0` | 172.16.255.1/32 | Administration |
| SW1 | Switch 3560-24PS | `GigabitEthernet0/1` | 10.10.1.2/24 | Gestion et lien vers R1 |
| SW1 | Switch 3560-24PS | `GigabitEthernet0/2` | — | Connexion du PC |
| PC | PC-PT | `FastEthernet0` | 10.10.1.10/24 | Poste de test et console |

## Câblage

| De | Vers | Type de câble |
|---|---|---|
| R1 `GigabitEthernet0/0` | SW1 `GigabitEthernet0/1` | Copper Straight-Through |
| SW1 `GigabitEthernet0/2` | PC `FastEthernet0` | Copper Straight-Through |
| PC `RS232` | R1 `Console` | Console (rolled) |

## Fichiers et emplacements

| Objet | Emplacement | Remarque |
|---|---|---|
| Dossier d'archive | `flash:configs/` | créé par `mkdir flash:configs` |
| Préfixe des versions | `flash:configs/R1` | numérotation automatique |
| Configuration de démarrage | `nvram:startup-config` | chargée au `reload` |
| Configuration active | `system:running-config` | comparée aux archives |

⚠️ Si Packet Tracer refuse `mkdir`, utiliser `path flash:R1` : les versions seront alors `flash:R1-1`, `flash:R1-2`, etc.
