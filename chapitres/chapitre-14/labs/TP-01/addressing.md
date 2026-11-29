# TP-01 : plan d'adressage

## Réseaux annoncés dans l'area 0

| Réseau | Masque | Usage |
| --- | --- | --- |
| 192.168.10.0 | 255.255.255.0 | LAN A, derrière R1 |
| 192.168.30.0 | 255.255.255.0 | LAN C, derrière R3 |
| 10.0.12.0 | 255.255.255.252 | Lien R1-R2 |
| 10.0.23.0 | 255.255.255.252 | Lien R2-R3 |
| 2.2.2.2 | 255.255.255.255 | Loopback de R2 |

## Interfaces des routeurs

| Routeur | Interface | Adresse IP | Masque | Commande `network` |
| --- | --- | --- | --- | --- |
| R1 | GigabitEthernet0/0 | 192.168.10.1 | 255.255.255.0 | `192.168.10.0 0.0.0.255 area 0` |
| R1 | GigabitEthernet0/1 | 10.0.12.1 | 255.255.255.252 | `10.0.12.0 0.0.0.3 area 0` |
| R2 | GigabitEthernet0/0 | 10.0.12.2 | 255.255.255.252 | `10.0.12.0 0.0.0.3 area 0` |
| R2 | GigabitEthernet0/1 | 10.0.23.2 | 255.255.255.252 | `10.0.23.0 0.0.0.3 area 0` |
| R2 | Loopback0 | 2.2.2.2 | 255.255.255.255 | `2.2.2.2 0.0.0.0 area 0` |
| R3 | GigabitEthernet0/0 | 10.0.23.3 | 255.255.255.252 | `10.0.23.0 0.0.0.3 area 0` |
| R3 | GigabitEthernet0/1 | 192.168.30.1 | 255.255.255.0 | `192.168.30.0 0.0.0.255 area 0` |

## Hôtes et identités

| Équipement | Adresse IP | Masque | Passerelle | Router-id |
| --- | --- | --- | --- | --- |
| PC1 | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 | Non applicable |
| PC3 | 192.168.30.10 | 255.255.255.0 | 192.168.30.1 | Non applicable |
| R1 | Non applicable | Non applicable | Non applicable | 1.1.1.1 |
| R2 | Non applicable | Non applicable | Non applicable | 2.2.2.2 |
| R3 | Non applicable | Non applicable | Non applicable | 3.3.3.3 |

## Paramètres OSPF

| Paramètre | Valeur |
| --- | --- |
| PID | 1 sur les trois routeurs (valeur locale) |
| Area | 0 sur toutes les interfaces |
| Hello / Dead | 10 s / 40 s |
| AD | 110 |
| Coût de référence | 100 Mbit/s, coût minimal 1 |
