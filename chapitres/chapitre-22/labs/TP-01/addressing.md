# Plan d'adressage du TP-01

## Réseaux

| Réseau | Masque | Usage | Passerelle |
| --- | --- | --- | --- |
| `192.168.10.0/24` | `255.255.255.0` | LAN 1, poste source PC1 | `192.168.10.1` (R1 `G0/0`) |
| `10.0.12.0/30` | `255.255.255.252` | Lien WAN point à point R1–R2 | Aucune (lien /30) |
| `192.168.20.0/24` | `255.255.255.0` | LAN 2, poste destinataire PC2 | `192.168.20.1` (R2 `G0/1`) |

## Interfaces des routeurs

| Équipement | Interface | Adresse IPv4 | Masque | État attendu |
| --- | --- | --- | --- | --- |
| R1 | `GigabitEthernet0/0` | `192.168.10.1` | `255.255.255.0` | `up/up` |
| R1 | `GigabitEthernet0/1` | `10.0.12.1` | `255.255.255.252` | `up/up` |
| R2 | `GigabitEthernet0/0` | `10.0.12.2` | `255.255.255.252` | `up/up` |
| R2 | `GigabitEthernet0/1` | `192.168.20.1` | `255.255.255.0` | `up/up` |

## Hôtes et services

| Équipement | Adresse IPv4 | Masque | Passerelle par défaut | Marquage attendu |
| --- | --- | --- | --- | --- |
| PC1 | `192.168.10.10` | `255.255.255.0` | `192.168.10.1` | `DSCP EF` après `PM_MARK_EF` |
| PC2 | `192.168.20.10` | `255.255.255.0` | `192.168.20.1` | Best effort (`CS0`) |
| SW1 | Aucune (VLAN 1) | — | — | Commutation seule |
| SW2 | Aucune (VLAN 1) | — | — | Commutation seule |

## Routes statiques

| Routeur | Réseau destination | Masque | Next-hop |
| --- | --- | --- | --- |
| R1 | `192.168.20.0` | `255.255.255.0` | `10.0.12.2` |
| R2 | `192.168.10.0` | `255.255.255.0` | `10.0.12.1` |

## Paramètres QoS

| Objet | Valeur | Application |
| --- | --- | --- |
| `CM_VOIX_EF` | `match dscp ef` | Classification en entrée de la politique WAN |
| `CM_SRC_PC1` | `match access-group 10` | Reconnaissance de l'hôte `192.168.10.10` |
| `PM_MARK_EF` | `set dscp ef` | `service-policy input` sur R1 `G0/0` |
| `PM_WAN_QOS` | `priority 128` puis `fair-queue` | `service-policy output` sur R1 `G0/1` |
| `access-list 10` | `permit host 192.168.10.10` | Sélection de la source à marquer |

⚠️ `priority 128` est exprimé en kbit/s. Cette valeur est un exercice pédagogique : elle doit être ajustée à la bande passante réelle du lien et au nombre de flux voix simultanés.
