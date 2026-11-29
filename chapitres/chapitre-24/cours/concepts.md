# Concepts — Supervision SNMP, syslog et NTP

## Les trois piliers de la supervision

| Pilier | Question posée | Protocole / service | Port principal |
| --- | --- | --- | --- |
| Interrogation | Quel est l'état de l'équipement maintenant ? | SNMP (v1, v2c, v3) | UDP 161 |
| Notification | Quelque chose vient de se produire | Traps SNMP, syslog | UDP 162 \| UDP 514 |
| Datation | À quelle heure cela s'est-il produit ? | NTP | UDP 123 |

Les trois services sont complémentaires : SNMP fournit des compteurs, syslog fournit des événements textuels, NTP rend ces événements comparables entre équipements.

## SNMP : communautés et MIB

SNMP fonctionne avec un **manager** (serveur de supervision) et un **agent** (routeur ou switch). Les informations sont organisées en MIB (Management Information Base), arborescence d'objets identifiés par des OID.

| Version | Authentification | Chiffrement | Remarque |
| --- | --- | --- | --- |
| SNMPv1 | Community en clair | Non | Historique, encore utilisé en lab |
| SNMPv2c | Community en clair | Non | Améliore les traps et les compteurs 64 bits |
| SNMPv3 | Utilisateur + mot de passe | Oui (authPriv) | Recommandé en production |

| Droits | Commande IOS | Effet |
| --- | --- | --- |
| Lecture seule | `snmp-server community public RO` | Autorise la lecture des objets MIB |
| Lecture-écriture | `snmp-server community prive RW` | Autorise aussi la **modification** de la configuration |

⚠️ Une communauté `RO` connue de tous expose la topologie et les compteurs. Une communauté `RW` permet de changer l'état de l'équipement : ne l'utilisez que dans un environnement de TP isolé, et privilégiez SNMPv3 en production.

## Traps et informations

Une **trap** est un message non sollicité envoyé par l'agent au manager lors d'un événement (lien down, redémarrage, seuil dépassé). À la différence d'une interrogation, l'agent prend l'initiative.

```cisco
snmp-server enable traps
snmp-server host 192.168.10.50 traps public
```

La première commande active les familles de traps, la seconde déclare le destinataire et la communauté. Sans `snmp-server enable traps`, le `snmp-server host` seul ne produit aucun envoi.

## Syslog : niveaux et centralisation

Syslog classe les messages par gravité, de `0` (urgent) à `7` (debug).

| Niveau | Mot-clé IOS | Signification |
| --- | --- | --- |
| 0 | `emergencies` | Système inutilisable |
| 1 | `alerts` | Action immédiate requise |
| 2 | `critical` | Condition critique |
| 3 | `errors` | Erreur fonctionnelle |
| 4 | `warnings` | Avertissement |
| 5 | `notifications` | Événement normal important (interface up/down) |
| 6 | `informational` | Information courante |
| 7 | `debugging` | Sortie de debug |

`logging trap informational` envoie les niveaux 0 à 5 inclus ; le mot-clé désigne le **niveau maximum** transmis. Sans `service timestamps log datetime`, les logs locaux n'ont pas de date fiable après redémarrage.

⚠️ Le niveau `debugging` peut générer un très grand volume de messages et charger le processeur : l'utiliser ponctuellement, puis revenir à `informational`.

## NTP : pourquoi synchroniser ?

NTP aligne l'horloge des équipements sur une source de référence (serveur PT, horloge atomique, ou routeur configuré en `ntp master`). Sans synchronisation, les logs de R1 et de R2 ne peuvent pas être mis en correspondance lors d'un incident.

- `ntp server <adresse>` : l'équipement devient **client** de la source.
- `ntp master <stratum>` : l'équipement devient **source** pour les autres (stratum 1 à 15, plus petit = plus précis).
- `show ntp status` donne l'état et le stratum ; `show ntp associations` liste les serveurs (`*` = synchronisé).

## Commandes de diagnostic utiles

| Commande | Information apportée |
| --- | --- |
| `show logging` | File tampon locale, niveaux actifs, destinataires distant |
| `show processes cpu history` | Histogramme CPU sur 60 s, 60 min et 72 h |
| `show interfaces counters errors` | Erreurs CRC, collisions, drops par interface |

## À retenir

- SNMP = interrogation + traps ; syslog = événements ; NTP = horodatage fiable.
- `RO` lit, `RW` modifie ; `logging host` déclare le serveur et `logging trap` filtre la gravité.
- Un log sans horloge synchronisée a une valeur limitée lors d'une analyse multi-équipements.
