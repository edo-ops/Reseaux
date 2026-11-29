# Fonctionnement — IPv6 sur Cisco IOS

## 1. Activer le routage et configurer les interfaces

`ipv6 unicast-routing` active le traitement des paquets IPv6 et l'émission des Router Advertisements. Sans cette commande, les interfaces existent mais le routeur ne transmet pas entre réseaux.

```cisco
R1# configure terminal
R1(config)# ipv6 unicast-routing
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ipv6 address 2001:db8:1:12::1/64
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface gigabitEthernet 0/1
R1(config-if)# ipv6 address fe80::1 link-local
R1(config-if)# ipv6 address 2001:db8:1:1::1/64
R1(config-if)# no shutdown
R1(config-if)# end
```

⚠️ Sans `ipv6 address fe80::1 link-local`, Cisco IOS calcule automatiquement une link-local à partir de l'adresse MAC de l'interface.

## 2. Vérifier l'état des interfaces

```cisco
R1# show ipv6 interface brief
GigabitEthernet0/0   [up/up]
    FE80::21B:54FF:FE9A:1000
    2001:DB8:1:12::1
GigabitEthernet0/1   [up/up]
    FE80::1
    2001:DB8:1:1::1
```

## 3. SLAAC et Router Advertisement

Un PC Packet Tracer en « Auto Config » écoute les Router Advertisements : le RA contient le préfixe /64 et la durée de validité. Le PC construit son identifiant d'interface, vérifie son unicité par détection d'adresse dupliquée puis utilise la link-local du routeur comme passerelle.

```cisco
R1(config-if)# ipv6 nd prefix 2001:db8:1:1::/64
R1(config-if)# ipv6 nd ra interval 30
R1(config-if)# ipv6 nd ra lifetime 1800
```

⚠️ Sans RA reçu, le PC n'obtient ni adresse globale ni passerelle : vérifier `ipv6 unicast-routing`, l'état `up/up` et le préfixe annoncé avant de modifier le PC.

## 4. Routes statiques et table de routage

```cisco
R1(config)# ipv6 route 2001:db8:1:2::/64 2001:db8:1:12::2
R1(config)# end
R1# show ipv6 route
C   2001:DB8:1:1::/64 [0/0]
     via GigabitEthernet0/1, directly connected
L   2001:DB8:1:1::1/128 [0/0]
     via GigabitEthernet0/1, receive
S   2001:DB8:1:2::/64 [1/0]
     via 2001:DB8:1:12::2
```

Le code `C` indique un réseau connecté, `L` l'adresse locale de l'interface et `S` une route statique. Le lien entre routeurs est directement connecté : aucune route supplémentaire n'est nécessaire.

## 5. Tester et dépanner

```cisco
R1# ping ipv6 2001:db8:1:12::2
Sending 5, 100-byte ICMP Echos to 2001:DB8:1:12::2, timeout is 2 seconds:
!!!!!
R1# ping ipv6 2001:db8:1:2::1 source gigabitEthernet 0/1
R1# traceroute ipv6 2001:db8:1:2::1
R1# show ipv6 neighbors
```

⚠️ Si `show ipv6 neighbors` reste vide, vérifier que les équipements partagent le même lien et que le PC possède une adresse global unicast.

## 6. Méthode de vérification

1. `show ipv6 interface brief` puis `show ipv6 route` sur les routeurs.
2. `ping ipv6` sur le lien direct, puis vers le réseau distant.
3. `ipconfig` sur le PC Packet Tracer pour confirmer l'adresse SLAAC.
