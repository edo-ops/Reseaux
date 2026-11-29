# 15. Fonctionnement : OSPF multi-zones en IOS

## 15.1 Configuration de l'ABR

R2 possède une interface dans l'area 0, une dans l'area 10 et un loopback dans le backbone. Une même interface ne peut appartenir qu'à une seule zone.

```cisco
R2(config)# router ospf 1
R2(config-router)# router-id 2.2.2.2
R2(config-router)# network 10.0.12.0 0.0.0.3 area 0
R2(config-router)# network 2.2.2.2 0.0.0.0 area 0
R2(config-router)# network 10.0.23.0 0.0.0.3 area 10
```

Les routeurs internes annoncent leurs réseaux dans une seule zone :

```cisco
R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
R3(config-router)# network 192.168.30.0 0.0.0.255 area 10
R3(config-router)# network 192.168.31.0 0.0.0.255 area 10
```

⚠️ Le PID `1` est local : il peut différer entre routeurs, mais l'area doit correspondre exactement des deux côtés d'un lien.

## 15.2 Résumé inter-zones

La commande s'applique sur l'ABR, dans le sens de la zone source vers les autres zones.

```cisco
R2(config-router)# area 10 range 192.168.30.0 255.255.254.0
R2# show ip route ospf
O IA    192.168.30.0/23 [110/3] via 10.0.12.2, 00:01:44, GigabitEthernet0/1
```

Le préfixe /23 couvre 192.168.30.0/24 et 192.168.31.0/24. ⚠️ `area range` ne s'applique pas aux routes externes : il faut les résumer sur l'ASBR avec `summary-address`.

## 15.3 Redistribution d'une statique

```cisco
R2(config)# ip route 172.16.99.0 255.255.255.0 10.0.23.1
R2(config)# router ospf 1
R2(config-router)# redistribute static subnets
R1# show ip route ospf
O E2    172.16.99.0/24 [110/20] via 10.0.12.2, 00:00:52, GigabitEthernet0/1
```

Le code `O E2` indique une route externe de type 2 : la métrique reste 20 dans tout le domaine OSPF. Avec `metric-type 1`, le coût interne jusqu'à l'ASBR s'ajoute à la métrique externe.

## 15.4 Route par défaut

```cisco
R2(config)# ip route 0.0.0.0 0.0.0.0 10.0.12.1
R2(config-router)# default-information originate
R3# show ip route ospf
O*E2 0.0.0.0/0 [110/1] via 10.0.23.2, 00:00:31, GigabitEthernet0/0
```

⚠️ Sans route 0.0.0.0/0 dans la table de R2, aucune LSA n'est générée. L'option `always` force la diffusion, utile lorsque la sortie WAN est temporairement indisponible.

## 15.5 Vérification du backbone et des ABR

```cisco
R1# show ip ospf border-routers
OSPF Process 1 internal Routing Table
i 2.2.2.2 [1] via 10.0.12.2, GigabitEthernet0/1, ABR, Area 0
R1# show ip ospf database summary
R1# show ip ospf database external
```

Sur IOS réel, `show ip ospf border-routers` liste les ABR et ASBR connus. Dans Packet Tracer, cette commande peut être absente : utiliser `show ip route` pour observer les routes `O IA` et `O E2`, et `show ip ospf database` pour voir les LSA récapitulatives.

## 15.6 Procédure de dépannage

1. Vérifier l'état `FULL` des voisins avec `show ip ospf neighbor`.
2. Confirmer que chaque lien appartient à la bonne area avec `show ip ospf interface`.
3. Contrôler la présence des LSA type 3 et 5 avec `show ip ospf database`.
4. Vérifier l'installation des routes `O IA` et `O E2` avec `show ip route`.
5. Tester la connectivité de bout en bout avec `ping` et `traceroute`.

⚠️ Une route `O IA` manquante indique le plus souvent un ABR mal déclaré ou un réseau omis dans la commande `network`.
