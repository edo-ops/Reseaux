# Plan d'adressage du TP-01

## Réseau principal

| Équipement | Interface | Adresse IPv4 | Masque | Passerelle | Description |
|---|---|---|---|---|---|
| R1 | `GigabitEthernet0/0` | 10.10.1.1 | 255.255.255.0 | — | LAN utilisateurs |
| R1 | `Loopback0` | 172.16.255.1 | 255.255.255.255 | — | Administration |
| SW1 | `GigabitEthernet0/1` | 10.10.1.2 | 255.255.255.0 | 10.10.1.1 | Gestion du switch |
| PC | `FastEthernet0` | 10.10.1.10 | 255.255.255.0 | 10.10.1.1 | Poste utilisateur |

## Paramètres d'accès

| Élément | Valeur | Commande de référence |
|---|---|---|
| Nom R1 | `R1` | `hostname R1` |
| Nom SW1 | `SW1` | `hostname SW1` |
| Secret enable | `Cisco123` | `enable secret Cisco123` |
| Mot de passe console | `Console123` | `line console 0` puis `password Console123` |
| Mot de passe VTY | `Vty123` | `line vty 0 4` puis `password Vty123` |
| Chiffrement des secrets | activé | `service password-encryption` |

## Convention de nommage

| Objet | Règle | Exemple |
|---|---|---|
| Routeur | `R` + numéro de site | `R1` |
| Switch | `SW` + numéro de site | `SW1` |
| Interface routeur | `GigabitEthernet0/0` | `g0/0` |
| Interface switch | `GigabitEthernet0/1` | `g0/1` |
| Loopback d'admin | `Loopback0`, /32 | `172.16.255.1/32` |
| Fichier de diagnostic | `techsupport-AAAAAMMJJ.txt` | `techsupport-20261129.txt` |

⚠️ La passerelle du switch est définie par `ip default-gateway` uniquement parce que le switch ne route pas entre VLAN dans ce TP. Sur un switch multilayer activé avec `ip routing`, une route par défaut est requise.

## Contrôles d'adressage attendus

| Test | Depuis | Commande | Résultat |
|---|---|---|---|
| Passerelle | PC | `ping 10.10.1.1` | réponse |
| Switch | R1 | `ping 10.10.1.2` | réponse |
| Loopback | R1 | `ping 172.16.255.1 source g0/0` | réponse |
| Voisin CDP | R1 | `show cdp neighbors detail` | `IP address: 10.10.1.2` |

⚠️ Sur le PC Packet Tracer, l'onglet Desktop > Command Prompt exécute `ping` ; les commandes `show` ne sont disponibles que sur R1 et SW1.
