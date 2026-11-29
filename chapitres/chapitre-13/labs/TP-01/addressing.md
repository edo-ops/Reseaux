# TP-01 : plan d'adressage

## Réseaux

| Réseau | Masque | Usage |
| --- | --- | --- |
| 192.168.10.0 | 255.255.255.0 | LAN A, derrière R1 |
| 192.168.20.0 | 255.255.255.0 | LAN B, derrière R2 |
| 192.168.30.0 | 255.255.255.0 | LAN C, derrière R3 |
| 10.0.12.0 | 255.255.255.252 | Lien série R1-R2 |
| 10.0.23.0 | 255.255.255.252 | Lien série R2-R3 |

## Interfaces des routeurs

| Routeur | Interface | Adresse IP | Masque | Rôle |
| --- | --- | --- | --- | --- |
| R1 | GigabitEthernet0/0 | 192.168.10.1 | 255.255.255.0 | Passerelle LAN A |
| R1 | Serial0/0/0 | 10.0.12.1 | 255.255.255.252 | Lien vers R2, DCE |
| R2 | Serial0/0/0 | 10.0.12.2 | 255.255.255.252 | Lien vers R1, DTE |
| R2 | Serial0/0/1 | 10.0.23.2 | 255.255.255.252 | Lien vers R3, DCE |
| R2 | GigabitEthernet0/0 | 192.168.20.1 | 255.255.255.0 | Passerelle LAN B |
| R3 | Serial0/0/0 | 10.0.23.1 | 255.255.255.252 | Lien vers R2, DTE |
| R3 | GigabitEthernet0/0 | 192.168.30.1 | 255.255.255.0 | Passerelle LAN C |

## Hôtes et paramètres

| Hôte | Adresse IP | Masque | Passerelle par défaut |
| --- | --- | --- | --- |
| PC1 | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 |
| PC2 | 192.168.20.10 | 255.255.255.0 | 192.168.20.1 |
| PC3 | 192.168.30.10 | 255.255.255.0 | 192.168.30.1 |

## Paramètres de routage

| Protocole | Valeur | Remarque |
| --- | --- | --- |
| RIP | version 2, `no auto-summary` | Multicast 224.0.0.9, AD 120 |
| EIGRP | système autonome 100, `no auto-summary` | Multicast 224.0.0.10, AD interne 90 |
| Clock rate | 64000 | Uniquement sur les extrémités DCE R1 S0/0/0 et R2 S0/0/1 |
