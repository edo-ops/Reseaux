# Plan d'adressage — TP-01 EtherChannel LACP

## Réseaux

| VLAN | Nom | Réseau | Masque | Usage |
|---|---|---|---|---|
| 10 | Utilisateurs | `192.168.10.0` | `255.255.255.0` | PC1 et PC2, SVI de test |
| 99 | Gestion | `192.168.99.0` | `255.255.255.0` | Accès d'administration des switches |
| — | Canal LACP | Aucune IP sur les membres | — | `Port-channel 1` en trunk 802.1Q |

## Adresses attribuées

| Équipement | Interface | Adresse IP | Masque | Passerelle | Rôle |
|---|---|---|---|---|---|
| SW1 | `Vlan10` | `192.168.10.1` | `255.255.255.0` | Locale | SVI utilisateur |
| SW1 | `Vlan99` | `192.168.99.11` | `255.255.255.0` | Locale | Gestion SW1 |
| SW2 | `Vlan10` | `192.168.10.2` | `255.255.255.0` | Locale | SVI utilisateur |
| SW2 | `Vlan99` | `192.168.99.12` | `255.255.255.0` | Locale | Gestion SW2 |
| PC1 | Carte réseau | `192.168.10.11` | `255.255.255.0` | `192.168.10.1` | Client de test |
| PC2 | Carte réseau | `192.168.10.12` | `255.255.255.0` | `192.168.10.2` | Client de test |
| SW1 et SW2 | `Port-channel 1` | Aucune | — | — | Trunk VLAN 10 et 99 |

## Paramètres LACP

| Paramètre | SW1 | SW2 |
|---|---|---|
| Numéro de canal | `1` | `1` |
| Mode | `active` | `active` |
| Priorité système | `100` | `32768` (par défaut) |
| Membres | `Fa0/1`, `Fa0/2` | `Fa0/1`, `Fa0/2` |
| VLAN natif du trunk | `99` | `99` |
| VLAN autorisés | `10,99` | `10,99` |
| Hachage | `src-dst-ip` | `src-dst-ip` |

Les deux PC sont dans le même sous-réseau : le ping de PC1 vers PC2 teste directement la continuité du canal, sans passer par un routeur.
