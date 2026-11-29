# TP-01 — Plan d'adressage

## Réseaux utilisés

| Réseau | Masque | Plage d'hôtes | Passerelle | Usage |
|---|---|---|---|---|
| 192.168.10.0/24 | 255.255.255.0 | 192.168.10.1 à 192.168.10.254 | 192.168.10.1 | LAN 1 : PC1, SW1, R1 G0/0 |
| 192.168.20.0/24 | 255.255.255.0 | 192.168.20.1 à 192.168.20.254 | 192.168.20.1 | LAN 2 : PC2, R1 G0/1 |

## Adressage par équipement

| Équipement | Interface | Adresse IP | Masque | Passerelle par défaut | VLAN |
|---|---|---|---|---|---|
| PC1 | FastEthernet0 | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 | Aucun (hôte) |
| SW1 | Vlan1 (gestion) | 192.168.10.2 | 255.255.255.0 | 192.168.10.1 | VLAN 1 |
| SW1 | FastEthernet0/1 | Aucune (couche 2) | — | — | VLAN 1 |
| SW1 | FastEthernet0/2 | Aucune (couche 2) | — | — | VLAN 1 |
| R1 | GigabitEthernet0/0 | 192.168.10.1 | 255.255.255.0 | Non requise | Aucun |
| R1 | GigabitEthernet0/1 | 192.168.20.1 | 255.255.255.0 | Non requise | Aucun |
| PC2 | FastEthernet0 | 192.168.20.10 | 255.255.255.0 | 192.168.20.1 | Aucun (hôte) |

## Règles à respecter

1. Chaque interface d'un même réseau possède une adresse unique : aucune adresse ne doit être dupliquée.
2. L'adresse réseau `192.168.10.0` et l'adresse de broadcast `192.168.10.255` ne sont pas attribuables.
3. La passerelle de PC1 et de SW1 est l'interface `GigabitEthernet0/0` de R1 ; celle de PC2 est `GigabitEthernet0/1`.
4. Le routeur n'a pas besoin de passerelle par défaut : il connaît directement les deux réseaux connectés.

⚠️ Une erreur de masque sur un PC (par exemple `255.255.0.0`) place des hôtes dans un réseau plus large et modifie la décision d'envoi à la passerelle : les `ping` peuvent alors échouer sans message d'erreur explicite.
