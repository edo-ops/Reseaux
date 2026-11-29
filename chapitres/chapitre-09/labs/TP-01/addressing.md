# TP 01 — Plan d'adressage

## Postes

| Hôte | Adresse IPv4 | Masque | Passerelle | VLAN | Commutateur et port |
|---|---|---|---|---|---|
| PC1 | 192.168.1.10 | 255.255.255.0 | Non utilisée | 1 (default) | SW1 G0/3 |
| PC2 | 192.168.1.11 | 255.255.255.0 | Non utilisée | 1 (default) | SW2 G0/3 |
| PC3 | 192.168.1.12 | 255.255.255.0 | Non utilisée | 1 (default) | SW3 G0/3 |

⚠️ Aucun routeur ni passerelle dans ce TP : les trois PC sont dans le même VLAN 1 et communiquent directement en couche 2 dès que STP a ouvert les chemins.

## Paramètres Spanning Tree

| Commutateur | Mode | Priorité VLAN 1 | Bridge ID attendu | Rôle initial |
|---|---|---|---|---|
| SW1 | rapid-pvst | 4096 | 4096 + adresse MAC de SW1 | Root bridge |
| SW2 | rapid-pvst | 8192 | 8192 + adresse MAC de SW2 | Non-root |
| SW3 | rapid-pvst | 32768 (défaut) | 32768 + adresse MAC de SW3 | Non-root |

| Port | Équipement | Rôle initial | État initial |
|---|---|---|---|
| G0/1 | SW1 vers SW2 | Designated | Forwarding |
| G0/2 | SW1 vers SW3 | Designated | Forwarding |
| G0/1 | SW2 vers SW1 | Root | Forwarding |
| G0/2 | SW2 vers SW3 | Designated | Forwarding |
| G0/1 | SW3 vers SW1 | Root | Forwarding |
| G0/2 | SW3 vers SW2 | Alternate | Discarding |
| G0/3 | SW1, SW2, SW3 vers PC | Edge (PortFast) | Forwarding |

## Après coupure du lien SW1 G0/1 - SW2 G0/1

| Port | Nouveau rôle | Nouvel état |
|---|---|---|
| SW3 G0/2 | Root | Forwarding |
| SW2 G0/2 | Designated | Forwarding |

## Vérification rapide

```cisco
SW1# show spanning-tree vlan 1
SW2# show spanning-tree vlan 1
SW3# show spanning-tree vlan 1
```

Retour au [TP 01](README.md) ou à la [topologie](topology.md).
