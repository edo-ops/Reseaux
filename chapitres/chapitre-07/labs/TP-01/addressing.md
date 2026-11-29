# TP 01 — Plan d'adressage

## VLAN du TP

| VLAN | Nom | Réseau | Masque | Plage utile | Rôle |
|---|---|---|---|---|---|
| 1 | default | 192.168.1.0 | 255.255.255.0 | 192.168.1.1 - 192.168.1.254 | Natif du trunk, non utilisé par les PC |
| 10 | Comptabilite | 192.168.10.0 | 255.255.255.0 | 192.168.10.1 - 192.168.10.254 | Postes comptabilité |
| 20 | Technique | 192.168.20.0 | 255.255.255.0 | 192.168.20.1 - 192.168.20.254 | Postes techniques |

⚠️ La passerelle des VLAN 10 et 20 (`.1`) est **réservée** : elle sera configurée au chapitre 08. Dans ce TP, aucun routeur n'est présent.

## Adressage des postes

| Hôte | Adresse IPv4 | Masque | Passerelle | VLAN | Port de rattachement |
|---|---|---|---|---|---|
| PC1 | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 (non actif) | 10 | SW1 G0/2 |
| PC2 | 192.168.20.10 | 255.255.255.0 | 192.168.20.1 (non actif) | 20 | SW1 G0/3 |
| PC3 | 192.168.10.11 | 255.255.255.0 | 192.168.10.1 (non actif) | 10 | SW2 G0/2 |
| PC4 | 192.168.20.11 | 255.255.255.0 | 192.168.20.1 (non actif) | 20 | SW2 G0/3 |

## Adressage des commutateurs

| Équipement | Interface | Adresse IPv4 | Masque | VLAN | Rôle |
|---|---|---|---|---|---|
| SW1 | Vlan1 | Aucune (défaut) | — | 1 | Commutateur de couche 2 |
| SW2 | Vlan1 | Aucune (défaut) | — | 1 | Commutateur de couche 2 |
| SW1 | G0/1 | Aucune | — | Trunk | Transport des VLAN 10 et 20 |
| SW2 | G0/1 | Aucune | — | Trunk | Transport des VLAN 10 et 20 |

## Paramètres du trunk

| Paramètre | Valeur sur SW1 | Valeur sur SW2 |
|---|---|---|
| Mode | trunk | trunk |
| VLAN natif | 1 | 1 |
| VLAN autorisés | 10,20 | 10,20 |
| Négociation DTP | désactivée (`nonegotiate`) | désactivée (`nonegotiate`) |

## Vérification rapide depuis l'invite IOS

```cisco
SW1# show running-config | section vlan
SW1# show interfaces trunk
```

Retour au [TP 01](README.md) ou à la [topologie](topology.md).
