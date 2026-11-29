# Adressage du TP-01 — TCP, UDP et ICMP

## Plan d'adressage IPv4

| Réseau | Préfixe | Passerelle | Usage |
| --- | --- | --- | --- |
| 192.168.10.0/24 | 255.255.255.0 | 192.168.10.1 | LAN du client PC1 |
| 10.0.0.0/30 | 255.255.255.252 | Aucune | Lien routeur à routeur |
| 192.168.20.0/24 | 255.255.255.0 | 192.168.20.1 | LAN du serveur SRV1 |

## Interfaces des équipements

| Équipement | Interface | Adresse IPv4 | Masque | Passerelle par défaut |
| --- | --- | --- | --- | --- |
| R1 | GigabitEthernet0/0 | 10.0.0.1 | 255.255.255.252 | Non applicable |
| R1 | GigabitEthernet0/1 | 192.168.10.1 | 255.255.255.0 | Non applicable |
| R2 | GigabitEthernet0/0 | 10.0.0.2 | 255.255.255.252 | Non applicable |
| R2 | GigabitEthernet0/1 | 192.168.20.1 | 255.255.255.0 | Non applicable |
| PC1 | NIC | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 |
| SRV1 | NIC | 192.168.20.80 | 255.255.255.0 | 192.168.20.1 |

## Paramètres applicatifs

| Paramètre | Valeur | Emplacement |
| --- | --- | --- |
| Adresse du serveur DNS | 192.168.20.80 | Configuration TCP/IP de PC1 |
| Nom DNS à résoudre | srv.exemple.local | Service DNS de SRV1 |
| URL de test HTTP | http://srv.exemple.local | Navigateur de PC1 |
| Port HTTP | 80 | Service HTTP de SRV1 |
| Port DNS | 53 | Service DNS de SRV1 |

## Routes statiques Cisco IOS

| Routeur | Réseau distant | Next-hop | Commande Cisco IOS |
| --- | --- | --- | --- |
| R1 | 192.168.20.0/24 | 10.0.0.2 | ip route 192.168.20.0 255.255.255.0 10.0.0.2 |
| R2 | 192.168.10.0/24 | 10.0.0.1 | ip route 192.168.10.0 255.255.255.0 10.0.0.1 |

⚠️ Le réseau 10.0.0.0/30 est directement connecté aux deux routeurs : aucune route statique n'est nécessaire pour le lien lui-même. Retrouvez la topologie dans [topology.md](topology.md) et les commandes complètes dans [running-config.txt](configurations/running-config.txt).
