# TP-01 — Plan d'adressage

## Adresses IPv4 attribuées

| Équipement | Interface | IPv4 | Masque | Passerelle par défaut | Commentaire |
|---|---|---|---|---|---|
| R1 | GigabitEthernet0/0 | 203.0.113.1 | 255.255.255.252 | non définie | face WAN simulée |
| R1 | GigabitEthernet0/1 | 192.168.10.1 | 255.255.255.0 | non définie | passerelle LAN |
| S1 | VLAN 1 | 192.168.10.2 | 255.255.255.0 | 192.168.10.1 | gestion du commutateur |
| PC-LAN | FastEthernet0 | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 | poste protégé |
| PC-EXT | FastEthernet0 | 203.0.113.2 | 255.255.255.252 | 203.0.113.1 | poste externe |

## Résumés utilisés par les ACL

| Réseau ou hôte | Préfixe | Wildcard IOS | Chaîne de correspondance |
|---|---|---|---|
| LAN complet | 192.168.10.0/24 | 0.0.0.255 | `192.168.10.0 0.0.0.255` |
| Hôte PC-LAN | 192.168.10.10/32 | 0.0.0.0 | `host 192.168.10.10` |
| Bloc privé 10 | 10.0.0.0/8 | 0.255.255.255 | `10.0.0.0 0.255.255.255` |
| Bloc privé 172.16 | 172.16.0.0/12 | 0.15.255.255 | `172.16.0.0 0.15.255.255` |
| Bloc privé 192.168 | 192.168.0.0/16 | 0.0.255.255 | `192.168.0.0 0.0.255.255` |
| Boucle locale | 127.0.0.0/8 | 0.255.255.255 | `127.0.0.0 0.255.255.255` |
| Lien local | 169.254.0.0/16 | 0.0.255.255 | `169.254.0.0 0.0.255.255` |
| Toutes adresses | 0.0.0.0/0 | 255.255.255.255 | `any` |

## Calcul du wildcard 172.16.0.0/12

Le masque `/12` vaut `255.240.0.0`, soit `11111111 11110000 00000000 00000000` en binaire. Son complément est `00000000 00001111 11111111 11111111`, soit `0.15.255.255` en décimal. Cette valeur couvre bien `172.16.0.0` à `172.31.255.255`.

⚠️ L'ACE `10 deny ip 10.0.0.0 0.255.255.255 any log` refuse aussi l'adresse d'usurpation `10.10.10.10` utilisée à l'étape 6 du TP : le premier octet est le seul à devoir correspondre.

⚠️ L'adresse `192.168.10.10` appartient au bloc refusé par l'ACE 30. C'est précisément pour cela que l'ACL est appliquée sur l'interface WAN en entrée : le trafic du LAN n'est jamais soumis à cette règle.

Les messages de journal signalent les refus avec la source, la destination et le compteur de paquets ; la commande `show logging` permet de les rapprocher des tests.
