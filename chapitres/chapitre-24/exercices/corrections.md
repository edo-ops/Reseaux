# Corrigés détaillés — Supervision SNMP, syslog et NTP

## Exercice 1 — Rôles et ports

| Protocole | Port UDP | Rôle de l'équipement réseau |
| --- | --- | --- |
| SNMP (interrogation) | 161 | L'équipement est **agent** : il répond au manager |
| SNMP (traps) | 162 | L'équipement est **émetteur** d'événements vers le manager |
| Syslog | 514 | L'équipement est **client** : il envoie ses messages au collecteur |
| NTP | 123 | L'équipement est **client** d'une horloge de référence (ou `master`) |

## Exercice 2 — Communautés SNMP

- `snmp-server community PublicRO RO` : crée une communauté de **lecture seule**. Le manager peut lire les objets MIB via `GET`, mais pas les modifier.
- `snmp-server community AdminRW RW` : crée une communauté de **lecture-écriture**. Elle autorise les requêtes `SET`, donc la modification de la configuration de l'équipement.
- `snmp-server host 192.168.10.50 traps PublicRO` : déclare le serveur destinataire des traps et la communauté utilisée pour ces envois.
- `snmp-server enable traps` : active réellement la génération des traps ; sans elle, le `host` seul ne suffit pas.

Le risque de `AdminRW` est une prise de contrôle : toute personne qui connaît la communauté peut modifier l'équipement. La règle est le droit minimal : `RO` pour la supervision, `RW` uniquement en laboratoire isolé, et SNMPv3 avec `authPriv` en production.

## Exercice 3 — Filtrage syslog

Les niveaux sont numérotés de `0` (le plus grave) à `7` (debug). `logging trap warnings` fixe le niveau maximum à `4` : les niveaux `0`, `1`, `2`, `3` et `4` sont envoyés, les niveaux `5`, `6` et `7` sont supprimés.

Le message `LINK-3-UPDOWN` est de niveau `3` : il **est donc transmis**. Pour recevoir les changements d'interface de niveau `5` (`NOTIFICATION`), il faut configurer `logging trap informational` (niveau `6`) ou `logging trap notifications` (niveau `5`).

## Exercice 4 — NTP

Un point `.` devant l'adresse signifie que le serveur est connu mais n'est pas sélectionné. `Clock is unsynchronized` confirme que l'horloge locale n'est pas alignée : la convergence n'a pas encore eu lieu, ou le service NTP n'est pas actif sur le serveur PT.

Commandes à vérifier :

```cisco
R1# show running-config | include ntp
R1# show ntp associations
R1# show ntp status
```

En configuration, contrôler `ntp server 192.168.10.50`, l'adresse source (`ntp source GigabitEthernet0/0`) et la connectivité (`ping 192.168.10.50`). Après convergence, `show ntp status` doit afficher `Clock is synchronized` et `show ntp associations` doit afficher un `*` devant l'adresse du serveur.

## Exercice 5 — Diagnostic

| Besoin | Commande | Information obtenue |
| --- | --- | --- |
| Saturation CPU | `show processes cpu history` | Histogrammes sur 60 s, 60 min et 72 h |
| Erreurs CRC | `show interfaces counters errors` | Compteurs `CRC`, `frame`, `overrun`, `input errors` par interface |
| Heure de l'incident | `show logging` avec `service timestamps log datetime msec` | Messages horodatés dans le tampon local |

NTP est indispensable car les horodatages locaux dérivent après un redémarrage et ne sont pas comparables entre équipements. Sans horloge commune, impossible d'affirmer qu'un message sur R1 précède un message sur le serveur ou sur un autre routeur.
