# Corrigés détaillés — QoS avec MQC

## Exercice 1 — Valeurs DSCP

| Marquage | Valeur décimale | Rôle |
| --- | --- | --- |
| `CS0` | 0 | Best effort, trafic ordinaire par défaut |
| `EF` | 46 | Expedited Forwarding, faible latence et faible gigue |
| `AF11` | 10 | Classe AF 1, faible probabilité de perte |
| `AF32` | 26 | Classe AF 3, probabilité de perte moyenne (`2`) |

`EF` est réservé à la voix parce que celle-ci tolère mal la gigue et les files d'attente longues : la classe bénéficie d'une file de priorité stricte. Un transfert de fichier tolère le délai et doit rester en `AF` ou `CS0` pour ne pas monopoliser cette file.

⚠️ Une classe `EF` sans limite de débit peut affamer toutes les autres classes : la valeur de `priority` doit rester réaliste.

## Exercice 2 — Class-map

`match-all` retient uniquement les paquets qui sont **à la fois** marqués `EF` **et** autorisés par l'ACL 20. Un paquet `EF` dont l'adresse n'est pas dans l'ACL n'appartient pas à la classe. Avec `match-any`, l'un des deux critères suffit : tous les paquets `EF` sont retenus, ainsi que tout paquet autorisé par l'ACL 20, même non marqué.

Vérification : `show class-map TEST`. La sortie indique explicitement `Match criteria: all` ou `any` et rappelle les critères.

## Exercice 3 — Politique et interface

```cisco
R1(config)# class-map match-any CM_AF
R1(config-cmap)# match dscp af11
R1(config-cmap)# exit
R1(config)# policy-map PM_WAN
R1(config-pmap)# class CM_AF
R1(config-pmap-c)# bandwidth percent 30
R1(config-pmap-c)# police 2000000 conform-action transmit exceed-action drop
R1(config-pmap-c)# exit
R1(config-pmap)# class class-default
R1(config-pmap-c)# fair-queue
R1(config-pmap-c)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# service-policy output PM_WAN
```

Points clés : `bandwidth percent` fixe un minimum garanti, `police` fixe un plafond immédiat avec perte, et `service-policy output` attache la politique à l'interface sortante. `show policy-map interface GigabitEthernet0/1` confirme l'application et affiche les compteurs `conform`/`exceed`.

## Exercice 4 — Police ou shape

Il faut utiliser `shape` : le dépassement est placé en file d'attente et étalé, ce qui évite de jeter les paquets vidéo, au prix d'un léger accroissement de la latence. `police` jetterait immédiatement les paquets au-delà du plafond et aggraverait les pertes déjà observées.

```cisco
R1(config)# policy-map PM_SHAPE
R1(config-pmap)# class class-default
R1(config-pmap-c)# shape average 2000000
R1(config-pmap-c)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# service-policy output PM_SHAPE
```

## Exercice 5 — Dépannage MQC

| Cause probable | Commande de contrôle | Correction attendue |
| --- | --- | --- |
| Aucun paquet n'est marqué `EF` en entrée | `show running-config interface GigabitEthernet0/0` puis `show policy-map interface GigabitEthernet0/0` | Appliquer `service-policy input PM_MARK_EF` ou vérifier le `set dscp ef` |
| Le critère de la classe ne correspond pas au trafic réel | `show class-map CM_VOIX_EF` | Corriger `match dscp ef` ou l'ACL associée |
| La politique est appliquée dans la mauvaise direction ou sur la mauvaise interface | `show policy-map interface GigabitEthernet0/1` et `show running-config interface GigabitEthernet0/1` | Repasser `service-policy output PM_WAN_QOS` sur l'interface WAN sortante |

À ajouter si nécessaire : `show ip route` pour vérifier que le trafic emprunte bien R1, et `show ip interface brief` pour confirmer que les interfaces sont `up/up`.

⚠️ Dans Cisco Packet Tracer, des compteurs à zéro peuvent aussi provenir du support partiel de la QoS : la configuration peut être correcte sans que la simulation incrémente les compteurs. Le diagnostic s'appuie alors sur `show policy-map` et `show running-config`.
