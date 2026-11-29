# 14. Fonctionnement : OSPF en IOS

## 14.1 Activation du processus

Le chiffre après `router ospf` est un **PID local** : il n'a pas besoin d'être identique entre routeurs. Le router-id est fixé explicitement pour garantir une identité stable.

```cisco
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# network 10.0.12.0 0.0.0.3 area 0
R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
R1(config-router)# passive-interface gigabitEthernet 0/0
```

Le masque générique `0.0.0.3` sélectionne exactement les interfaces dans 10.0.12.0/30. ⚠️ Une interface non couverte par une commande `network` n'envoie aucun hello et n'est pas annoncée.

## 14.2 Router-id et coût

```cisco
R2(config)# interface loopback 0
R2(config-if)# ip address 2.2.2.2 255.255.255.255
R2(config-router)# router-id 2.2.2.2
R2(config-if)# interface gigabitEthernet 0/1
R2(config-if)# ip ospf cost 20
R2(config-if)# ip ospf priority 10
```

`ip ospf cost` force le coût d'une interface ; `ip ospf priority` oriente l'élection du DR (0 = jamais DR). Après un changement de router-id :

```cisco
R2# clear ip ospf process
Reset ALL OSPF processes? [no]: yes
```

## 14.3 Vérification du voisinage

```cisco
R1# show ip ospf neighbor
Neighbor ID     Pri   State      Dead Time   Address         Interface
2.2.2.2          10    FULL/DR    00:00:35    10.0.12.2       GigabitEthernet0/1
R1# show ip ospf interface gigabitEthernet 0/1
Internet Address 10.0.12.1/30, Area 0
  Hello timer 10s, Dead timer 40s
R1# show ip protocols
Routing Protocol is "ospf 1"
  Distance: 110
```

L'état `FULL/DR` indique une adjacency complète et le rôle de DR du voisin. `2-WAY/DROTHER` est normal entre deux routeurs qui ne sont ni DR ni BDR.

## 14.4 Base de données et routes

```cisco
R1# show ip ospf database
       OSPF Router with ID (1.1.1.1)
 Router Link States (Area 0)
 Link ID         ADV Router   Age   Seq#       Checksum  Link count
 1.1.1.1         1.1.1.1      320   0x80000004 0x00B47A  3
 2.2.2.2         2.2.2.2      305   0x80000005 0x006D21  3
 10.0.12.2       2.2.2.2      310   0x80000002 0x0031F5
R1# show ip route ospf
O    192.168.30.0/24 [110/3] via 10.0.12.2, 00:02:14, GigabitEthernet0/1
O    2.2.2.2/32 [110/2] via 10.0.12.2, 00:02:14, GigabitEthernet0/1
```

Le code `O` désigne une route OSPF intra-zone, `[110/3]` l'AD et le coût cumulé.

## 14.5 Dépannage courant

```cisco
R1# debug ip ospf adj
R1# show ip ospf neighbor detail
R1# show ip ospf database router self-originate
```

⚠️ Si un voisin reste en `INIT` : vérifier les hello, le masque /30 et les ACL éventuelles. S'il reste en `EXSTART`, vérifier que le MTU est identique des deux côtés. Si aucun voisin n'apparaît, vérifier `network`, l'area et l'état `up/up` de l'interface.

## 14.6 Résumé des commandes essentielles

`router ospf 1`, `router-id`, `network ... area 0`, `passive-interface`, `ip ospf cost`, `ip ospf priority`, `show ip ospf neighbor`, `show ip ospf database`, `show ip route ospf`, `show ip ospf interface`.
