# TP-01 — Plan d'adressage du VPN

## Adresses IPv4

| Équipement | Interface | IPv4 | Masque | Rôle |
|---|---|---|---|---|
| R1 | GigabitEthernet0/0 | 203.0.113.1 | 255.255.255.252 | lien public vers ISP |
| ISP | GigabitEthernet0/0 | 203.0.113.2 | 255.255.255.252 | extrémité du lien site 1 |
| ISP | GigabitEthernet0/1 | 198.51.100.1 | 255.255.255.252 | extrémité du lien site 2 |
| R2 | GigabitEthernet0/0 | 198.51.100.2 | 255.255.255.252 | lien public vers ISP |
| R1 | GigabitEthernet0/1 | 192.168.1.1 | 255.255.255.0 | passerelle LAN site 1 |
| R2 | GigabitEthernet0/1 | 192.168.2.1 | 255.255.255.0 | passerelle LAN site 2 |
| R1 | Tunnel0 | 172.16.12.1 | 255.255.255.252 | extrémité locale du tunnel |
| R2 | Tunnel0 | 172.16.12.2 | 255.255.255.252 | extrémité distante du tunnel |
| PC1 | FastEthernet0 | 192.168.1.10 | 255.255.255.0 | poste du site 1 |
| PC2 | FastEthernet0 | 192.168.2.10 | 255.255.255.0 | poste du site 2 |

## Passerelles par défaut et routes

| Équipement | Passerelle par défaut | Route statique ajoutée |
|---|---|---|
| PC1 | 192.168.1.1 | aucune |
| PC2 | 192.168.2.1 | aucune |
| R1 | 203.0.113.2 (ISP) | 192.168.2.0/24 via 172.16.12.2 |
| R2 | 198.51.100.1 (ISP) | 192.168.1.0/24 via 172.16.12.1 |

## Paramètres cryptographiques

| Paramètre | Valeur retenue | Symétrie requise |
|---|---|---|
| Politique ISAKMP | `crypto isakmp policy 10` | identique sur R1 et R2 |
| Chiffrement phase 1 | `encr aes` | identique |
| Hachage phase 1 | `hash sha` | identique |
| Authentification | `authentication pre-share` | identique |
| Groupe Diffie-Hellman | `group 2` | identique |
| Clé prépartagée | `CISCO-VPN-2026` | strictement identique |
| Transform-set | `esp-aes esp-sha-hmac` | identique |
| Trafic intéressant R1 | `permit gre host 203.0.113.1 host 198.51.100.2` | miroir sur R2 |
| Trafic intéressant R2 | `permit gre host 198.51.100.2 host 203.0.113.1` | miroir sur R1 |
| MTU du tunnel | 1400 octets | recommandé des deux côtés |
| MSS TCP | 1360 octets | recommandé des deux côtés |

⚠️ La clé prépartagée est un secret de laboratoire. Sur un réseau opéré, une clé unique par pair et un renouvellement régulier sont nécessaires ; le chapitre 21 présente l'authentification par certificat.

⚠️ Les adresses `203.0.113.0/24` et `198.51.100.0/24` appartiennent aux blocs de documentation RFC 5737 : elles jouent ici le rôle d'adresses publiques.
