# Fonctionnement — SNMP, syslog et NTP sur Cisco IOS

## 1. Horodatage et fuseau
```cisco
R1(config)# service timestamps log datetime msec
R1(config)# service timestamps debug datetime msec
R1(config)# clock timezone CET 1
```

Sans ces commandes, `show logging` affiche des durées depuis le démarrage au lieu de dates exploitables.

## 2. SNMP en lecture seule
```cisco
R1(config)# snmp-server community SurveillanceRO RO
R1(config)# snmp-server location Baie-Principale
R1(config)# snmp-server host 192.168.10.50 traps SurveillanceRO
R1(config)# snmp-server enable traps
```

La communauté autorise les `GET` ; `snmp-server host` déclare le destinataire des traps et `enable traps` active leur génération.
```cisco
R1(config)# snmp-server community EcritureTemporaire RW
```

⚠️ `RW` autorise les `SET`, donc la modification de l'équipement. En production, préférez SNMPv3 avec `authPriv`.

## 3. Centraliser les logs
```cisco
R1(config)# logging host 192.168.10.50
R1(config)# logging trap informational
R1(config)# logging source-interface GigabitEthernet0/0
R1(config)# logging buffered 16384 informational
R1(config)# logging on
R1# show logging
```

`logging trap informational` transmet les niveaux 0 à 5 ; le mot-clé désigne le niveau **maximum**. `logging source-interface` fixe l'adresse source des paquets UDP 514. `show logging` affiche le tampon et `Logging to 192.168.10.50`.

## 4. Synchroniser par NTP
```cisco
R1(config)# ntp server 192.168.10.50
R1(config)# ntp source GigabitEthernet0/0
R1# show ntp status
R1# show ntp associations
```

`show ntp status` indique `Clock is synchronized` et le stratum. Dans `show ntp associations`, `*` désigne le serveur sélectionné, `.` un serveur connu mais non retenu.
```cisco
R2(config)# ntp master 3
```

⚠️ `ntp master 3` fait de R2 une source de stratum 3 : évitez toute boucle de synchronisation entre routeurs.

## 5. Générer et observer un événement
```cisco
R1(config)# interface GigabitEthernet0/1
R1(config-if)# shutdown
R1(config-if)# no shutdown
R1# show logging
R1# show interfaces GigabitEthernet0/1 counters errors
```

Le changement d'état produit un message visible en local et dans l'onglet **Services > SYSLOG** du serveur PT. ⚠️ La réception des traps SNMP n'est pas toujours simulée : la preuve côté routeur est apportée par `show snmp` et `show snmp host`.

## 6. Contrôler charge, erreurs et dépannage
```cisco
R1# show processes cpu history
R1# show interfaces counters errors
R1# show interfaces status
```

`show processes cpu history` donne trois histogrammes (60 s, 60 min, 72 h). Une hausse des compteurs `CRC` ou `input errors` indique un problème physique ou de duplex.

| Symptôme | Commande | Correction probable |
| --- | --- | --- |
| Aucun log reçu | `show logging` | Vérifier `logging host` et `logging trap` |
| Horloge non synchronisée | `show ntp associations` | Activer le service NTP du serveur PT |
| Trap absent | `show snmp host` | Ajouter `snmp-server enable traps` |
