# TP-01 — Plan d'adressage VLSM

## Réseaux et plages

| Réseau | Masque | Adresse de broadcast | Premier hôte | Dernier hôte | Usage |
|---|---|---|---|---|---|
| 192.168.1.0/24 | 255.255.255.0 | 192.168.1.255 | 192.168.1.1 | 192.168.1.254 | LAN de R1 |
| 192.168.2.0/24 | 255.255.255.0 | 192.168.2.255 | 192.168.2.1 | 192.168.2.254 | LAN de R2 |
| 192.168.3.0/24 | 255.255.255.0 | 192.168.3.255 | 192.168.3.1 | 192.168.3.254 | LAN de R3 |
| 10.0.12.0/30 | 255.255.255.252 | 10.0.12.3 | 10.0.12.1 | 10.0.12.2 | Lien R1-R2 |
| 10.0.23.0/30 | 255.255.255.252 | 10.0.23.3 | 10.0.23.1 | 10.0.23.2 | Lien R2-R3 |

## Adressage par interface

| Équipement | Interface | Adresse IP | Masque | Passerelle par défaut | VLAN |
|---|---|---|---|---|---|
| PC1 | FastEthernet0 | 192.168.1.10 | 255.255.255.0 | 192.168.1.1 | Aucun |
| R1 | GigabitEthernet0/1 | 192.168.1.1 | 255.255.255.0 | Non requise | Aucun |
| R1 | GigabitEthernet0/0 | 10.0.12.1 | 255.255.255.252 | Non requise | Aucun |
| R2 | GigabitEthernet0/0 | 10.0.12.2 | 255.255.255.252 | Non requise | Aucun |
| R2 | GigabitEthernet0/1 | 10.0.23.1 | 255.255.255.252 | Non requise | Aucun |
| R2 | GigabitEthernet0/2 | 192.168.2.1 | 255.255.255.0 | Non requise | Aucun |
| PC2 | FastEthernet0 | 192.168.2.10 | 255.255.255.0 | 192.168.2.1 | Aucun |
| R3 | GigabitEthernet0/0 | 10.0.23.2 | 255.255.255.252 | Non requise | Aucun |
| R3 | GigabitEthernet0/1 | 192.168.3.1 | 255.255.255.0 | Non requise | Aucun |
| PC3 | FastEthernet0 | 192.168.3.10 | 255.255.255.0 | 192.168.3.1 | Aucun |

## Routes statiques associées

| Routeur | Réseau distant | Masque | Next-hop |
|---|---|---|---|
| R1 | 192.168.2.0 | 255.255.255.0 | 10.0.12.2 |
| R1 | 192.168.3.0 | 255.255.255.0 | 10.0.12.2 |
| R1 | 10.0.23.0 | 255.255.255.252 | 10.0.12.2 |
| R3 | 192.168.1.0 | 255.255.255.0 | 10.0.23.1 |
| R3 | 192.168.2.0 | 255.255.255.0 | 10.0.23.1 |
| R3 | 10.0.12.0 | 255.255.255.252 | 10.0.23.1 |

⚠️ R2 n'a aucune route statique dans ce TP : ses trois interfaces sont directement connectées aux réseaux concernés. Une route statique superflue sur R2 serait sans effet mais nuirait à la clarté du plan.
