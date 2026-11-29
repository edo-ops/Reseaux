# 18 — TP 01 : plan d'adressage

## Réseau

| Réseau | Masque | Rôle |
|---|---|---|
| `192.168.10.0/24` | `255.255.255.0` | LAN d'administration entre la PC et R1 |

## Équipements

| Équipement | Interface | Adresse IP | Masque | Passerelle par défaut |
|---|---|---|---|---|
| R1 | GigabitEthernet0/0 | `192.168.10.1` | `255.255.255.0` | — |
| PC-ADMIN | FastEthernet0 | `192.168.10.10` | `255.255.255.0` | `192.168.10.1` |

## Paramètres d'accès

| Élément | Valeur | Remarque |
|---|---|---|
| Nom d'utilisateur SSH | `admin` | Compte local créé par `username admin secret` |
| Mot de passe SSH | `Admin123!` | Demandé après `ssh -l admin 192.168.10.1` |
| Mot de passe enable | `Cisco123!` | Demandé après la commande `enable` |
| Mot de passe console | `Console123!` | Accès local de secours |
| Domaine IOS | `reseau.local` | Nécessaire à la génération RSA |
| Taille de clé RSA | `1024` bits | Valeur acceptée par Packet Tracer |
| Version SSH | `2` | Telnet désactivé sur `line vty 0 4` |
| Blocage | 3 échecs en 60 s → 120 s | Commande `login block-for` |

⚠️ Les mots de passe de cet exercice sont pédagogiques : en production, utiliser des valeurs longues et distinctes pour chaque compte.

## Vérification de connectivité

| Test | Attendu |
|---|---|
| `ping 192.168.10.1` depuis la PC | Réponses ICMP |
| `ssh -l admin 192.168.10.1` | Invitation de mot de passe puis `R1>` |
| `telnet 192.168.10.1` | Connexion refusée |
| `show ip ssh` sur R1 | `SSH Enabled - version 2.0` |
| `show users` sur R1 | Session `vty 0`, utilisateur `admin`, source `192.168.10.10` |
