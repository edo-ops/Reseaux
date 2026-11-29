# TP 01 — Plan d'adressage

## Passerelles du routeur R1

| Interface logique | VLAN | Adresse IPv4 | Masque | Encapsulation |
|---|---|---|---|---|
| GigabitEthernet0/0 | Aucune | Aucune | — | Interface physique, seulement `no shutdown` |
| GigabitEthernet0/0.10 | 10 | 192.168.10.1 | 255.255.255.0 | `encapsulation dot1q 10` |
| GigabitEthernet0/0.20 | 20 | 192.168.20.1 | 255.255.255.0 | `encapsulation dot1q 20` |
| Vlan1 (natif) | 1 | Non configurée | — | Trames non taguées, sans sous-interface dédiée |

## Postes

| Hôte | Adresse IPv4 | Masque | Passerelle par défaut | VLAN | Commutateur et port |
|---|---|---|---|---|---|
| PC1 | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 | 10 | SW1 G0/3 |
| PC2 | 192.168.20.10 | 255.255.255.0 | 192.168.20.1 | 20 | SW1 G0/4 |
| PC3 | 192.168.10.11 | 255.255.255.0 | 192.168.10.1 | 10 | SW2 G0/2 |
| PC4 | 192.168.20.11 | 255.255.255.0 | 192.168.20.1 | 20 | SW2 G0/3 |

⚠️ La passerelle doit être l'adresse de la **sous-interface du VLAN local** : un PC du VLAN 10 qui utilise 192.168.20.1 ne sortira jamais de son VLAN.

## VLAN et trunks

| VLAN | Nom | Réseau | Ports d'accès |
|---|---|---|---|
| 10 | Comptabilite | 192.168.10.0/24 | SW1 G0/3, SW2 G0/2 |
| 20 | Technique | 192.168.20.0/24 | SW1 G0/4, SW2 G0/3 |
| 1 | default | Non utilisé | Natif sur tous les trunks |

| Lien trunk | Ports | VLAN autorisés | VLAN natif |
|---|---|---|---|
| R1 vers SW1 | R1 G0/0 - SW1 G0/1 | 10,20 | 1 |
| SW1 vers SW2 | SW1 G0/2 - SW2 G0/1 | 10,20 | 1 |

## Routes attendues dans R1

```cisco
R1# show ip route
C    192.168.10.0/24 is directly connected, GigabitEthernet0/0.10
C    192.168.20.0/24 is directly connected, GigabitEthernet0/0.20
```

Retour au [TP 01](README.md) ou à la [topologie](topology.md).
