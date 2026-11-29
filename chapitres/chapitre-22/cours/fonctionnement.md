# Fonctionnement — Le MQC pas à pas
## 1. Chemin d'un paquet

Un paquet entrant est classé, remarqué, orienté vers une file ou une limite de débit, puis émis. Les classes sont évaluées dans l'ordre de déclaration ; `class-default` termine la liste.
## 2. Classification avec `class-map`
```cisco
R1(config)# class-map match-any CM_VOIX
R1(config-cmap)# match dscp ef
R1(config-cmap)# exit
R1(config)# class-map match-all CM_AF11
R1(config-cmap)# match dscp af11
R1(config-cmap)# match access-group 10
R1(config-cmap)# exit
R1(config)# access-list 10 permit 192.168.10.10 0.0.0.0
```

`CM_VOIX` retient tout paquet `EF` ; `CM_AF11` exige `AF11` **et** une source autorisée par l'ACL 10.
## 3. Marquage en entrée
```cisco
R1(config)# policy-map PM_MARK
R1(config-pmap)# class CM_VOIX
R1(config-pmap-c)# set dscp ef
R1(config-pmap-c)# exit
R1(config)# interface GigabitEthernet0/0
R1(config-if)# service-policy input PM_MARK
```

Marquer près de la source (`input`) propage le DSCP avant tout goulet ; un `set` en `output` ne fait que tracer le trafic après traitement.

⚠️ Dans Packet Tracer, `set dscp` est accepté mais pas toujours simulé : vérifiez `show running-config`.
## 4. Traitement en sortie
```cisco
R1(config)# policy-map PM_WAN
R1(config-pmap)# class CM_VOIX
R1(config-pmap-c)# priority 128
R1(config-pmap-c)# exit
R1(config-pmap)# class CM_AF11
R1(config-pmap-c)# bandwidth percent 30
R1(config-pmap-c)# police 2000000 conform-action transmit exceed-action drop
R1(config-pmap-c)# exit
R1(config-pmap)# class class-default
R1(config-pmap-c)# fair-queue
R1(config-pmap-c)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# service-policy output PM_WAN
```

La voix a une file stricte de 128 kbit/s. AF11 a au moins 30 % du lien mais est **jetée** au-delà de 2 Mbit/s par `police` ; le reste est partagé par `fair-queue`.

⚠️ IOS refuse `bandwidth` dans une classe qui contient déjà `priority`.
## 5. Shaping : étaler plutôt que jeter
```cisco
R1(config)# class-map match-any CM_VIDEO
R1(config-cmap)# match dscp af41
R1(config-cmap)# exit
R1(config)# policy-map PM_SHAPE
R1(config-pmap)# class CM_VIDEO
R1(config-pmap-c)# shape average 1000000
R1(config-pmap-c)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# service-policy output PM_SHAPE
```

`shape average 1000000` plafonne à 1 Mbit/s en lissant les rafales : les excès attendent en file, au prix de latence. ⚠️ Une seule `service-policy output` est autorisée par interface : marquez en `input`, planifiez en `output`.
## 6. Vérification
```cisco
R1# show class-map
R1# show policy-map
R1# show policy-map interface GigabitEthernet0/1
R1# show running-config interface GigabitEthernet0/1
```

Un compteur à zéro peut venir d'un `match` incorrect, d'une politique dans la mauvaise direction ou d'un DSCP non reçu. ⚠️ En Packet Tracer, des compteurs nuls ne prouvent pas une erreur de configuration.
## 7. Aperçu `auto qos`
```cisco
R1(config)# interface GigabitEthernet0/1
R1(config-if)# auto qos voip cisco-phone
```

`auto qos` génère les objets MQC types pour la voix : un point de départ à adapter au débit réel (⚠️ support partiel dans Packet Tracer).
