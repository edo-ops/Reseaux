# Plan d'adressage du TP-01

## Adresses IPv4

| Équipement | Interface | Adresse IPv4 | Masque | Passerelle | Description |
|---|---|---|---|---|---|
| R1 | `GigabitEthernet0/0` | 10.10.1.1 | 255.255.255.0 | — | LAN vers SW1 |
| R1 | `Loopback0` | 172.16.255.1 | 255.255.255.255 | — | Administration |
| SW1 | `GigabitEthernet0/1` | 10.10.1.2 | 255.255.255.0 | 10.10.1.1 | Gestion du switch |
| PC | `FastEthernet0` | 10.10.1.10 | 255.255.255.0 | 10.10.1.1 | Poste de test |

## Fichiers d'archive attendus

| Version | Fichier | Contenu |
|---|---|---|
| 1 | `flash:configs/R1-1` | configuration initiale avec description d'origine |
| 2 | `flash:configs/R1-2` | description `LAN - version 2` et `no ip redirects` |
| 3 | `flash:configs/R1-3` | configuration restaurée après `configure replace` |

⚠️ La numérotation dépend du nombre de snapshots réellement créés : `show archive` fait foi. Si `mkdir` a été refusé, les fichiers sont `flash:R1-1`, `flash:R1-2`, etc.

## Paramètres d'accès et d'archivage

| Paramètre | Valeur | Commande IOS |
|---|---|---|
| Nom du routeur | `R1` | `hostname R1` |
| Secret enable | `Cisco123` | `enable secret Cisco123` |
| Préfixe d'archive | `flash:configs/R1` | `path flash:configs/R1` |
| Nombre de versions | 10 | `maximum 10` |
| Snapshot à la sauvegarde | activé | `write-memory` |
| Journal des changements | activé avec masquage | `logging enable`, `hidekeys` |

## Convention de nommage

| Objet | Règle | Exemple |
|---|---|---|
| Routeur | `R` + numéro de site | `R1` |
| Switch | `SW` + numéro de site | `SW1` |
| Description d'interface | `Rôle - vers équipement port` | `LAN - vers SW1 g0/1` |
| Préfixe d'archive | `NOMCONFIG` du routeur | `R1-1` |
| Modèle de configuration | `MODELE-<rôle>-v<numéro>` | `MODELE-ROUTEUR-v1.3` |

## Contrôles

| Test | Commande | Résultat attendu |
|---|---|---|
| Adresses actives | `show ip interface brief` | `g0/0` et `Loopback0` `up/up` |
| Connectivité | `ping 10.10.1.2` | 5 signaux d'exclamation |
| Différence | `show archive config differences flash:configs/R1-1 flash:configs/R1-2` | lignes `+` et `-` |
| Restauration | `show running-config \| section interface GigabitEthernet0/0` | description d'origine |
