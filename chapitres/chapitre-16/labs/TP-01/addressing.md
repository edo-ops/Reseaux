# 16 — TP 01 : plan d'adressage

## Réseaux

| Réseau | Masque | Rôle | Routeur de sortie |
|---|---|---|---|
| `192.168.10.0/24` | `255.255.255.0` | LAN interne, côté `inside` | R1 `192.168.10.1` |
| `203.0.113.0/30` | `255.255.255.252` | Lien WAN R1 ↔ R2, côté `outside` | R2 `203.0.113.2` |
| `198.51.100.0/24` | `255.255.255.0` | Réseau du serveur externe | R2 `198.51.100.1` |

## Équipements

| Équipement | Interface | Adresse IP | Masque | Passerelle par défaut |
|---|---|---|---|---|
| R1 | GigabitEthernet0/0 | `192.168.10.1` | `255.255.255.0` | — |
| R1 | GigabitEthernet0/1 | `203.0.113.1` | `255.255.255.252` | — |
| R2 | GigabitEthernet0/0 | `203.0.113.2` | `255.255.255.252` | — |
| R2 | GigabitEthernet0/1 | `198.51.100.1` | `255.255.255.0` | — |
| PC-LAN | FastEthernet0 | `192.168.10.20` | `255.255.255.0` | `192.168.10.1` |
| SRV-WEB | FastEthernet0 | `192.168.10.10` | `255.255.255.0` | `192.168.10.1` |
| SRV-EXT | FastEthernet0 | `198.51.100.10` | `255.255.255.0` | `198.51.100.1` |

## Traductions attendues

| Élément | Valeur | Remarque |
|---|---|---|
| Inside local du PC | `192.168.10.20` | Adresse réelle sur le LAN |
| Inside global du PC | `203.0.113.1` | Adresse de `Gi0/1` de R1 |
| Inside local du serveur HTTP | `192.168.10.10` | Serveur Packet Tracer |
| Inside global publié | `203.0.113.1:8080` | Port externe de la publication |
| Port interne du serveur | `80` | Service HTTP par défaut |
| ACL de traduction | `access-list 1 permit 192.168.10.0 0.0.0.255` | Masque générique |

⚠️ Le PC et le serveur interne doivent utiliser des adresses distinctes : `192.168.10.20` pour le PC, `192.168.10.10` pour `SRV-WEB`.

## Routes statiques

| Routeur | Commande Cisco IOS | Objectif |
|---|---|---|
| R1 | `ip route 0.0.0.0 0.0.0.0 203.0.113.2` |tout trafic vers Internet |
| R2 | `ip route 192.168.10.0 255.255.255.0 203.0.113.1` |retour vers le LAN traduit |

Fix typo: cells "|tout" should be "| tout". Let me edit.<tool_call:6124c78e>edit<arg_key:6124c78e>path</arg_key:6124c78e><arg_value:6124c78e>/home/debian/Reseau/chapitres/chapitre-16/labs/TP-01/addressing.md