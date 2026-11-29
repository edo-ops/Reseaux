# TP-01 : plan d'adressage

## Réseaux et zones

| Réseau | Masque | Zone | Usage |
| --- | --- | --- | --- |
| 192.168.10.0 | 255.255.255.0 | 0 | LAN A derrière R1 |
| 10.0.12.0 | 255.255.255.252 | 0 | Lien R1-R2 |
| 2.2.2.2 | 255.255.255.255 | 0 | Loopback de R2 |
| 10.0.23.0 | 255.255.255.252 | 10 | Lien R2-R3 |
| 192.168.30.0 | 255.255.255.0 | 10 | LAN B derrière R3 |
| 192.168.31.0 | 255.255.255.0 | 10 | Loopback de R3 |
| 172.16.99.0 | 255.255.255.0 | Externe | Statique redistribuée sur R2 |

## Interfaces des routeurs

| Routeur | Interface | Adresse IP | Masque | `network ... area` |
| --- | --- | --- | --- | --- |
| R1 | GigabitEthernet0/0 | 192.168.10.1 | 255.255.255.0 | `192.168.10.0 0.0.0.255 area 0` |
| R1 | GigabitEthernet0/1 | 10.0.12.1 | 255.255.255.252 | `10.0.12.0 0.0.0.3 area 0` |
| R2 | GigabitEthernet0/0 | 10.0.12.2 | 255.255.255.252 | `10.0.12.0 0.0.0.3 area 0` |
| R2 | GigabitEthernet0/1 | 10.0.23.2 | 255.255.255.252 | `10.0.23.0 0.0.0.3 area 10` |
| R2 | Loopback0 | 2.2.2.2 | 255.255.255.255 | `2.2.2.2 0.0.0.0 area 0` |
| R3 | GigabitEthernet0/0 | 10.0.23.1 | 255.255.255.252 | `10.0.23.0 0.0.0.3 area 10` |
| R3 | GigabitEthernet0/1 | 192.168.30.1 | 255.255.255.0 | `192.168.30.0 0.0.0.255 area 10` |
| R3 | Loopback0 | 192.168.31.1 | 255.255.255.0 | `192.168.31.0 0.0.0.255 area 10` |

## Hôtes, routeurs et agrégat

| Équipement | Adresse IP | Passerelle par défaut | Router-id |
| --- | --- | --- | --- |
| PC1 | 192.168.10.10 | 192.168.10.1 | Non applicable |
| PC3 | 192.168.30.10 | 192.168.30.1 | Non applicable |
| R1 | Non applicable | Non applicable | 1.1.1.1 |
| R2 | Non applicable | 0.0.0.0 via 10.0.12.1 | 2.2.2.2 |
| R3 | Non applicable | Non applicable | 3.3.3.3 |
| Agrégat area 10 | 192.168.30.0/23 | Annoncé par R2 vers l'area 0 | Non applicable |

## Routes statiques de R2

| Commande | Rôle |
| --- | --- |
| `ip route 172.16.99.0 255.255.255.0 10.0.23.1` | Réseau externe redistribué en `O E2` |
| `ip route 0.0.0.0 0.0.0.0 10.0.12.1` | Condition à `default-information originate` |
