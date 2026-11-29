# 13. Fonctionnement : RIP et EIGRP en IOS

## 13.1 Activation de RIP version 2

`router rip` ouvre le mode de configuration du processus. `network` déclare les réseaux **classful** dont les interfaces participent à RIP ; la version 2 transporte le masque dans les mises à jour.

```cisco
R1(config)# router rip
R1(config-router)# version 2
R1(config-router)# no auto-summary
R1(config-router)# network 10.0.0.0
R1(config-router)# network 192.168.10.0
R1(config-router)# passive-interface gigabitEthernet 0/0
```

⚠️ `passive-interface` sur le LAN annonce le réseau sans envoyer de mises à jour inutiles aux PC.

## 13.2 Vérification RIP

```cisco
R1# show ip protocols
  Sending updates every 30 seconds, next due in 12 seconds
  Invalid after 180 seconds, hold down 180, flushed after 240
  Distance: 120
R1# show ip rip database
10.0.23.0/30    [1] via 10.0.12.2, 00:00:07, Serial0/0/0
192.168.30.0/24 [2] via 10.0.12.2, 00:00:07, Serial0/0/0
R1# show ip route rip
R    192.168.20.0/24 [120/1] via 10.0.12.2, 00:00:09, Serial0/0/0
R    192.168.30.0/24 [120/2] via 10.0.12.2, 00:00:09, Serial0/0/0
```

Le code `R` désigne une route RIP ; `[120/2]` indique l'AD et le nombre de sauts.

## 13.3 Activation d'EIGRP

Le nombre après `router eigrp` est un **numéro de système autonome**, pas un PID : il doit être identique sur R1, R2 et R3. Les commandes `network` acceptent un masque générique (wildcard).

```cisco
R2(config)# router eigrp 100
R2(config-router)# no auto-summary
R2(config-router)# network 10.0.12.0 0.0.0.3
R2(config-router)# network 10.0.23.0 0.0.0.3
R2(config-router)# network 192.168.20.0 0.0.0.255
R2(config-router)# passive-interface gigabitEthernet 0/0
```

⚠️ Selon la version de Packet Tracer, la forme classful `network 10.0.0.0` peut être exigée ; elle fonctionne aussi sur IOS réel.

## 13.4 Vérification EIGRP

```cisco
R2# show ip eigrp neighbors
0   10.0.12.1       Se0/0/0        11  00:04:12    40   240  0  5
1   10.0.23.1       Se0/0/1        12  00:04:05    38   228  0  3
R2# show ip eigrp topology
P 192.168.10.0/24, 1 successors, FD is 281600
        via 10.0.12.1 (281600/128256), Serial0/0/0
R2# show ip route eigrp
D    192.168.10.0/24 [90/281600] via 10.0.12.1, 00:03:58, Serial0/0/0
```

`P` = route passive et stable, `FD` = feasible distance, `D` = route EIGRP dans la table.

## 13.5 Convergence et bascule

Après la coupure du lien R2-R3, RIP attend l'expiration du timer invalid ; EIGRP détecte la perte du voisin par l'expiration du hold timer et promeut un feasible successor s'il existe.

```cisco
R2# debug ip rip
RIP: received v2 update from 10.0.12.1 on Serial0/0/0
R2# undebug all
```

⚠️ `clear ip route *` force le recalcul : utile en TP, à éviter en production. `debug eigrp fsm` se réserve à un dépannage court.

## 13.6 Comparaison des AD

`show ip route 192.168.30.0` affiche « Known via "eigrp 100", distance 90, metric 281600 ». Si RIP et EIGRP sont actifs ensemble, EIGRP (AD 90) gagne sur RIP (AD 120) avant toute comparaison de métrique. Pour tester RIP seul, retirer EIGRP avec `no router eigrp 100`.
