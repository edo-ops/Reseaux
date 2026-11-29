# Adressage du TP-01 — Réseau IPv6

## Préfixes IPv6

| Préfixe | Longueur | Rôle | Routeur annonceur |
| --- | --- | --- | --- |
| 2001:db8:1:1::/64 | /64 | LAN du client PC1 | R1 sur G0/1 |
| 2001:db8:1:12::/64 | /64 | Lien entre R1 et R2 | Aucun RA nécessaire |
| 2001:db8:1:2::/64 | /64 | LAN du client PC2 | R2 sur G0/1 |

## Interfaces des routeurs Cisco IOS

| Équipement | Interface | Adresse link-local | Adresse globale |
| --- | --- | --- | --- |
| R1 | GigabitEthernet0/0 | Attribuée automatiquement | 2001:db8:1:12::1/64 |
| R1 | GigabitEthernet0/1 | fe80::1 | 2001:db8:1:1::1/64 |
| R2 | GigabitEthernet0/0 | Attribuée automatiquement | 2001:db8:1:12::2/64 |
| R2 | GigabitEthernet0/1 | fe80::2 | 2001:db8:1:2::1/64 |

## Hôtes Packet Tracer

| Équipement | Mode de configuration | Préfixe obtenu | Passerelle par défaut |
| --- | --- | --- | --- |
| PC1 | IPv6 Auto Config (SLAAC) | 2001:db8:1:1::/64 | fe80::1 |
| PC2 | IPv6 Auto Config (SLAAC) | 2001:db8:1:2::/64 | fe80::2 |

⚠️ L'adresse globale exacte des PC dépend de leur identifiant d'interface : elle est relevée avec `ipconfig` dans l'invite de commandes Packet Tracer et n'est donc pas fixée à l'avance dans ce tableau.

## Routes statiques Cisco IOS

| Routeur | Préfixe distant | Next-hop | Commande Cisco IOS |
| --- | --- | --- | --- |
| R1 | 2001:db8:1:2::/64 | 2001:db8:1:12::2 | ipv6 route 2001:db8:1:2::/64 2001:db8:1:12::2 |
| R2 | 2001:db8:1:1::/64 | 2001:db8:1:12::1 | ipv6 route 2001:db8:1:1::/64 2001:db8:1:12::1 |

⚠️ Le préfixe `2001:db8::/32` est réservé à la documentation. Retrouver la topologie dans [topology.md](topology.md) et les configurations complètes dans [running-config.txt](configurations/running-config.txt).
