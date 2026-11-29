# 16. Fonctionnement — traductions sur Cisco IOS

## 16.1 Quatre étapes de configuration

Sur le routeur Cisco 2911 de Packet Tracer, la mise en œuvre suit toujours le même ordre : adresser les interfaces, marquer les côtés `inside` et `outside`, sélectionner le trafic avec une ACL, puis créer la règle de traduction.

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# ip nat inside
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 203.0.113.1 255.255.255.252
R1(config-if)# ip nat outside
R1(config-if)# no shutdown
R1(config-if)# exit
```

⚠️ Oublier `ip nat inside` ou `ip nat outside` est la cause la plus fréquente de traduction absente : IOS ne sait pas quel côté traduire.

## 16.2 PAT avec l'adresse de l'interface

L'ACL numérotée 1 sélectionne le LAN. Le mot clé `overload` active le PAT sur l'adresse de l'interface WAN.

```cisco
R1(config)# access-list 1 permit 192.168.10.0 0.0.0.255
R1(config)# ip nat inside source list 1 interface GigabitEthernet0/1 overload
R1(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.2
```

Le masque générique `0.0.0.255` est l'inverse du masque `255.255.255.0` : il désigne exactement `192.168.10.0/24`.

## 16.3 NAT statique et publication TCP

Pour rendre le serveur interne `192.168.10.10` joignable depuis l'extérieur, on crée une traduction statique. Le port externe 8080 est redirigé vers le port HTTP 80 du serveur Packet Tracer.

```cisco
R1(config)# ip nat inside source static tcp 192.168.10.10 80 203.0.113.1 8080 extendable
```

⚠️ Le mot clé `extendable` évite le conflit avec la règle PAT qui utilise déjà `203.0.113.1` comme adresse globale. Sans lui, IOS peut refuser la règle.

## 16.4 NAT dynamique par pool

Quand plusieurs adresses publiques sont disponibles, un pool remplace `interface` :

```cisco
R1(config)# ip nat pool LAN-POOL 203.0.113.5 203.0.113.10 netmask 255.255.255.0
R1(config)# ip nat inside source list 1 pool LAN-POOL
```

Sans `overload`, une adresse du pool est réservée à une seule session interne tant qu'elle n'a pas expiré.

## 16.5 Vérification et purge

```cisco
R1# show ip nat translations
Pro  Inside global         Inside local          Outside local        Outside global
tcp  203.0.113.1:8080      192.168.10.10:80      ---                  ---
icmp 203.0.113.1:1         192.168.10.20:1       198.51.100.10:1      198.51.100.10:1
R1# show ip nat statistics
Total active translations: 2 (1 static, 1 dynamic)
Outside interfaces: GigabitEthernet0/1
Inside interfaces: GigabitEthernet0/0
Hits: 34  Misses: 2
R1# clear ip nat translation *
```

⚠️ `clear ip nat translation *` coupe toutes les sessions PAT actives : les communications en cours sont interrompues et doivent repartir d'une nouvelle requête.

## 16.6 Méthode de dépannage

1. `show ip interface brief` : interfaces `up/up` et adresses correctes ?
2. `show running-config | include ip nat` : marquages inside/outside et règle présents ?
3. `show access-lists` : l'ACL contient-elle bien le réseau LAN avec le bon masque générique ?
4. `show ip route` : route par défaut vers le routeur WAN ?
5. `show ip nat translations` après un test : une entrée apparaît-elle ?
6. `debug ip nat` : le paquet déclenche-t-il une traduction en temps réel ?
