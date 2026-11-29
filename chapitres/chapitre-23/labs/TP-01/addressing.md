# Plan d'adressage du TP-01

## Réseaux

| Réseau | Masque | Usage | Passerelle des postes |
| --- | --- | --- | --- |
| `192.168.10.0/24` | `255.255.255.0` | LAN des postes et interfaces HSRP | `192.168.10.254` (VIP du groupe 10) |
| `10.0.12.0/30` | `255.255.255.252` | Lien point à point R1–R2, suivi par `track` | Aucune (lien /30) |

## Interfaces des routeurs

| Équipement | Interface | Adresse IPv4 | Masque | Rôle |
| --- | --- | --- | --- | --- |
| R1 | `GigabitEthernet0/0` | `192.168.10.1` | `255.255.255.0` | Interface membre du groupe HSRP 10 |
| R1 | `GigabitEthernet0/1` | `10.0.12.1` | `255.255.255.252` | Lien WAN suivi (`track`, pénalité 30) |
| R2 | `GigabitEthernet0/0` | `192.168.10.2` | `255.255.255.0` | Interface membre du groupe HSRP 10 |
| R2 | `GigabitEthernet0/1` | `10.0.12.2` | `255.255.255.252` | Lien WAN de secours |

## Hôtes et passerelle virtuelle

| Équipement | Adresse IPv4 | Masque | Passerelle par défaut |
| --- | --- | --- | --- |
| PC1 | `192.168.10.10` | `255.255.255.0` | `192.168.10.254` |
| SW1 | Aucune (VLAN 1) | — | — |
| Passerelle virtuelle HSRP | `192.168.10.254` | `255.255.255.0` | Configurée avec `standby 10 ip` |

## Paramètres HSRP

| Paramètre | R1 | R2 |
| --- | --- | --- |
| Version | `standby version 2` | `standby version 2` |
| Groupe | `10` | `10` |
| IP virtuelle | `192.168.10.254` | `192.168.10.254` |
| Priorité | `110` | `100` |
| `preempt` | Oui | Oui |
| `track` | `GigabitEthernet0/1 30` | Aucun |
| État initial attendu | `Active` | `Standby` |
| État après `shutdown` de R1 `G0/0` | `Init`/inactif | `Active` |

## Paramètres VRRP (aperçu, non activés pendant le TP)

| Paramètre | R1 | R2 |
| --- | --- | --- |
| Groupe | `10` | `10` |
| IP virtuelle | `192.168.10.254` | `192.168.10.254` |
| Priorité | `110` | `100` |
| Rôle attendu | `Master` | `Backup` |
| Vérification | `show vrrp` | `show vrrp` |

⚠️ Ne pas superposer HSRP et VRRP avec la même adresse virtuelle : les deux protocoles enverraient des annonces concurrentes et les postes pourraient observer des bascules successives.
