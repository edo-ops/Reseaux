# Plan d'adressage — TP-01 DHCP et DNS

## Réseaux

| Réseau | Masque | Usage | Serveur DHCP |
|---|---|---|---|
| `192.168.10.0` | `255.255.255.0` | VLAN 10, clients et serveur DNS | R1, pool `VLAN10` |
| `192.168.20.0` | `255.255.255.0` | VLAN 20, extension avec relais | R1, pool `VLAN20` |
| `10.0.12.0` | `255.255.255.252` | Lien R1—R2 | Aucun |

## Adresses fixes

| Équipement | Interface | Adresse IP | Masque | Rôle |
|---|---|---|---|---|
| R1 | `GigabitEthernet0/0` | `192.168.10.1` | `255.255.255.0` | Passerelle VLAN 10 |
| R1 | `GigabitEthernet0/1` | `10.0.12.1` | `255.255.255.252` | Lien vers R2 |
| R2 | `GigabitEthernet0/0` | `10.0.12.2` | `255.255.255.252` | Lien vers R1 |
| R2 | `GigabitEthernet0/1` | `192.168.20.1` | `255.255.255.0` | Passerelle VLAN 20 |
| Serveur DNS | Carte réseau | `192.168.10.53` | `255.255.255.0` | Service DNS Packet Tracer |

## Plages DHCP distribuées par R1

| Pool | Réseau | Première adresse | Dernière adresse | Passerelle | Serveur DNS |
|---|---|---|---|---|---|
| `VLAN10` | `192.168.10.0/24` | `192.168.10.11` | `192.168.10.254` | `192.168.10.1` | `192.168.10.53` |
| `VLAN20` | `192.168.20.0/24` | `192.168.20.11` | `192.168.20.254` | `192.168.20.1` | `192.168.10.53` |

## Exclusions IOS

| Commande | Adresses concernées | Motif |
|---|---|---|
| `ip dhcp excluded-address 192.168.10.1 192.168.10.10` | `.1` à `.10` | Passerelle et réservations |
| `ip dhcp excluded-address 192.168.10.53` | `.53` | Serveur DNS |
| `ip dhcp excluded-address 192.168.20.1 192.168.20.10` | `.1` à `.10` | Passerelle du VLAN 20 |

## Enregistrements DNS du serveur PT

| Nom | Type | Adresse |
|---|---|---|
| `www.reseau.local` | A | `192.168.10.80` |
| `r1.reseau.local` | A | `192.168.10.1` |
