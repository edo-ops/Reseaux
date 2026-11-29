# Plan d'adressage du TP-01

## Réseau de supervision

| Réseau | Masque | Usage | Passerelle |
| --- | --- | --- | --- |
| `192.168.10.0/24` | `255.255.255.0` | LAN de supervision et services | `192.168.10.1` (R1 `G0/0`) |

## Équipements

| Équipement | Interface | Adresse IPv4 | Masque | Passerelle par défaut |
| --- | --- | --- | --- | --- |
| R1 | `GigabitEthernet0/0` | `192.168.10.1` | `255.255.255.0` | — |
| Serveur PT | `FastEthernet0` | `192.168.10.50` | `255.255.255.0` | `192.168.10.1` |
| PC1 | `FastEthernet0` | `192.168.10.10` | `255.255.255.0` | `192.168.10.1` |
| SW1 | VLAN 1 | Aucune | — | — |

## Ports et services

| Service | Protocole | Port UDP | Adresse du serveur | Configuration R1 |
| --- | --- | --- | --- | --- |
| SNMP interrogation | SNMPv2c | 161 | `192.168.10.50` | `snmp-server community SurveillanceRO RO` |
| SNMP traps | SNMPv2c | 162 | `192.168.10.50` | `snmp-server host ... traps SurveillanceRO` |
| Syslog | Syslog | 514 | `192.168.10.50` | `logging host 192.168.10.50` |
| NTP | NTP | 123 | `192.168.10.50` | `ntp server 192.168.10.50` |

## Paramètres de supervision

| Paramètre | Valeur |
| --- | --- |
| Communauté SNMP (lecture seule) | `SurveillanceRO` |
| Communauté SNMP (lecture-écriture) | Aucune pendant le TP |
| `snmp-server location` | `Baie-Principale` |
| `snmp-server contact` | `equipe-reseau@example.com` |
| Niveau syslog transmis | `informational` (niveaux 0 à 5) |
| Taille du tampon local | `16384` octets |
| Source des paquets syslog et NTP | `GigabitEthernet0/0` (`192.168.10.1`) |
| Stratum du serveur PT | Valeur par défaut du service NTP simulé |

## Vérifications d'adressage

| Commande | Attendu |
| --- | --- |
| `show ip interface brief` sur R1 | `GigabitEthernet0/0` en `up/up` avec `192.168.10.1` |
| `ping 192.168.10.50` depuis R1 | Réussite |
| `ping 192.168.10.10` depuis R1 | Réussite |
| `show ntp associations` sur R1 | Serveur `192.168.10.50` sélectionné (`*`) après convergence |

⚠️ Le niveau `informational` n'inclut pas les messages `debugging` (niveau 7). Pour un diagnostic ponctuel, augmenter temporairement le niveau puis revenir à `informational`.
