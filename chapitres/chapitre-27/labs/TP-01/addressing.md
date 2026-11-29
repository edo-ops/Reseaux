# Plan d'adressage du TP-01

## Adresses IPv4

| Équipement | Interface | Adresse IPv4 | Masque | Passerelle | Description |
|---|---|---|---|---|---|
| R1 | `GigabitEthernet0/0` | 192.168.10.1 | 255.255.255.0 | — | Passerelle VLAN 10 |
| SW1 | `Vlan10` | 192.168.10.2 | 255.255.255.0 | 192.168.10.1 | Gestion SW1 |
| SW2 | `Vlan10` | 192.168.10.3 | 255.255.255.0 | 192.168.10.1 | Gestion SW2 |
| PC1 | `FastEthernet0` | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 | Poste de référence |
| PC2 | `FastEthernet0` | 192.168.10.20 | 255.255.255.0 | 192.168.10.1 | Poste affecté |

## Attribution des VLAN

| VLAN | Nom | Réseau | Ports |
|---|---|---|---|
| 10 | `Utilisateurs` | 192.168.10.0/24 | SW1 `g0/2`, `g0/3` ; SW2 `g0/2` ; trunk `g0/1` |
| 20 | `Serveurs` | 192.168.20.0/24 | trunk `g0/1` uniquement (non utilisé dans le TP) |

⚠️ Le VLAN 20 est volontairement déclaré sur le trunk : la panne simule une erreur de liste « allowed vlan » où seul 20 subsiste après modification.

## Convention de nommage

| Objet | Règle | Exemple |
|---|---|---|
| Routeur | `R` + numéro | `R1` |
| Switch | `SW` + numéro | `SW1` |
| VLAN utilisateurs | 10 sur tous les sites | `Utilisateurs` |
| Description d'un access | `ACCES - <périphérique> VLAN <n>` | `ACCES - PC2 VLAN 10` |
| Description d'un trunk | `TRUNK - vers <voisin>` | `TRUNK - vers SW2` |

## Contrôles d'adressage

| Test | Depuis | Commande | Résultat sain |
|---|---|---|---|
| Passerelle | PC1 | `ping 192.168.10.1` | 5 réponses |
| Voisin VLAN | PC1 | `ping 192.168.10.20` | 5 réponses |
| Route connectée | R1 | `show ip route connected` | `192.168.10.0/24 is directly connected` |
| Gestion | R1 | `ping 192.168.10.3` | 5 réponses |
