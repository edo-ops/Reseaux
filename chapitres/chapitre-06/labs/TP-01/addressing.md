# Adressage du TP-01 — Switch Cisco IOS 2960

## Plan d'adressage IPv4

| Réseau | Préfixe | Passerelle | Usage |
| --- | --- | --- | --- |
| 192.168.1.0/24 | 255.255.255.0 | 192.168.1.1 | VLAN 1 de management et hôtes |

## Interfaces et hôtes

| Équipement | Interface | Adresse IPv4 | Masque | Rôle |
| --- | --- | --- | --- | --- |
| SW1 | Vlan1 | 192.168.1.2 | 255.255.255.0 | Adresse de management SSH |
| SW1 | FastEthernet0/1 | Aucune | Non applicable | Port de couche 2 vers PC1 |
| SW1 | FastEthernet0/2 | Aucune | Non applicable | Port de couche 2 vers PC2 |
| PC1 | NIC | 192.168.1.10 | 255.255.255.0 | Client SSH |
| PC2 | NIC | 192.168.1.11 | 255.255.255.0 | Hôte du VLAN 1 |

## Paramètres d'accès

| Paramètre | Valeur | Commande ou emplacement |
| --- | --- | --- |
| Hostname | SW1 | `hostname SW1` |
| Domaine | exemple.local | `ip domain-name exemple.local` |
| Utilisateur SSH | admin | `username admin privilege 15 secret Admin123` |
| Mot de passe enable | Cisco123 | `enable secret Cisco123` |
| Mot de passe console | Console123 | `password Console123` sous `line console 0` |
| Version SSH | 2 | `ip ssh version 2` |
| Adresse cible du client | 192.168.1.2 | `ssh -l admin 192.168.1.2` depuis PC1 |

⚠️ La passerelle 192.168.1.1 est déclarée avec `ip default-gateway` sur le switch : elle n'est utile que pour joindre le switch depuis un autre réseau. Les PC1 et PC2 sont dans le même sous-réseau, donc aucune passerelle n'est nécessaire pour le TP local.

Retrouvez la topologie dans [topology.md](topology.md) et la configuration complète dans [running-config.txt](configurations/running-config.txt).
