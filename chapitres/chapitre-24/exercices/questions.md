# Exercices — Supervision SNMP, syslog et NTP

Répondez par écrit avant de consulter [corrections.md](corrections.md). Aucune réponse n'est donnée dans ce fichier.

## Exercice 1 — Rôles et ports

Complétez le tableau mental suivant : quel service utilise le port UDP 161, lequel le UDP 162, lequel le UDP 514 et lequel le UDP 123 ? Indiquez pour chacun si l'équipement réseau est client, serveur ou agent.

## Exercice 2 — Communautés SNMP

Un administrateur saisit :

```cisco
snmp-server community PublicRO RO
snmp-server community AdminRW RW
snmp-server host 192.168.10.50 traps PublicRO
snmp-server enable traps
```

Expliquez le rôle de chaque ligne. Quel risque représente la communauté `AdminRW` ? Que faut-il retenir de la différence entre `RO` et `RW` ?

## Exercice 3 — Filtrage syslog

La commande `logging trap warnings` est configurée. Quels niveaux sont envoyés au serveur ? Le message `LINK-3-UPDOWN` (niveau 3) est-il transmis ? Que faut-il changer pour le recevoir ?

## Exercice 4 — NTP

Sur R1, `show ntp associations` affiche une ligne commençant par un point `.` devant `192.168.10.50`, et `show ntp status` indique `Clock is unsynchronized`. Interprétez ces deux sorties. Donnez les deux commandes à vérifier en configuration et la commande à attendre pour confirmer la synchronisation.

## Exercice 5 — Diagnostic

Après une panne, l'exploitant souhaite savoir (a) si le processeur a été saturé, (b) si une interface présente des erreurs CRC et (c) à quelle heure l'incident a commencé. Donnez les commandes IOS correspondantes et expliquez pourquoi NTP est indispensable pour le point (c).
