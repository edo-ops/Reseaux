# Topologie du TP-01

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC["PC-PT\n10.10.1.10/24\n passerelle 10.10.1.1"] -->|"Fa0"| SW1["SW1\n3560-24PS\ng0/1 : 10.10.1.2/24"]
    SW1 -->|"g0/1 vers g0/0"| R1["R1\n2911\ng0/0 : 10.10.1.1/24"]
    R1 -->|"Loopback0"| LO["Administration\n172.16.255.1/32"]
    R1 -.->|"Console"| PC
```

## Équipements et rôles

| Équipement | Modèle Packet Tracer | Interface / port | Adresse | Rôle |
|---|---|---|---|---|
| R1 | Routeur 2911 | `GigabitEthernet0/0` | 10.10.1.1/24 | Passerelle du LAN, source CDP |
| R1 | Routeur 2911 | `Loopback0` | 172.16.255.1/32 | Interface d'administration |
| SW1 | Switch 3560-24PS | `GigabitEthernet0/1` | 10.10.1.2/24 | Commutation et gestion |
| SW1 | Switch 3560-24PS | `GigabitEthernet0/2` | — | Connexion du PC |
| PC | PC-PT | `FastEthernet0` | 10.10.1.10/24 | Poste de test et console |

## Câblage

| De | Vers | Type de câble |
|---|---|---|
| R1 `GigabitEthernet0/0` | SW1 `GigabitEthernet0/1` | Copper Straight-Through |
| SW1 `GigabitEthernet0/2` | PC `FastEthernet0` | Copper Straight-Through |
| PC `RS232` | R1 `Console` | Console (rolled) |

## Résultat attendu de la découverte CDP

| Équipement | Voisin annoncé | Port local | Port distant | Capacité |
|---|---|---|---|---|
| R1 | SW1 | `GigabitEthernet0/0` | `GigabitEthernet0/1` | Switch |
| SW1 | R1 | `GigabitEthernet0/1` | `GigabitEthernet0/0` | Router |

⚠️ Si `show cdp neighbors` est vide, vérifier que CDP n'est pas désactivé par `no cdp run` en configuration globale ou `no cdp enable` sur l'interface.
