# TP-01 — Filtrage entrant avec une ACL WAN_IN sur R1

## Objectif du TP

Configurer sur R1 une ACL étendue nommée `WAN_IN` qui bloque en entrée du WAN les sources privées et réservées, autorise les réponses des sessions initiées depuis le LAN et journalise les refus. Une dernière étape active `ip verify unicast reverse-path` et compare les deux mécanismes.

## Matériel Cisco Packet Tracer

- Routeur R1 (2911, deux interfaces GigabitEthernet actives), commutateur S1 (2960), deux PC-PT (`PC-LAN`, `PC-EXT`) et trois câbles Copper Straight-Through.
- Cisco Packet Tracer 8 ou supérieur. Le plan d'adressage est détaillé dans [addressing.md](addressing.md) et la topologie dans [topology.md](topology.md).

⚠️ Le bloc `203.0.113.0/24` simule un Internet public : c'est une convention pédagogique (RFC 5737).

## Étapes guidées

**1. Câblage et adressage.** Relier `R1 Gi0/1` à `S1 Fa0/1`, `S1 Fa0/2` à `PC-LAN` et `R1 Gi0/0` à `PC-EXT`. Dans l'onglet *Desktop* de chaque PC, ouvrir *IP Configuration* et saisir adresse, masque et passerelle du plan d'adressage.
```cisco
R1> enable
R1# configure terminal
R1(config)# logging buffered 8192 informational
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 203.0.113.1 255.255.255.252
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
```

**2. Connectivité de référence.** Vérifier les deux sens avant tout filtrage.
```cisco
R1# show ip interface brief
R1# ping 203.0.113.2
R1# ping 192.168.10.10
```

Résultat attendu : les deux interfaces sont `up/up` et les pings donnent `!!!!`. Le ping de `PC-LAN` vers `203.0.113.2` réussit également.

**3. Rédaction de `WAN_IN`.** Refuser les sources privées et réservées, autoriser les retours, puis journaliser le refus final.
```cisco
R1(config)# ip access-list extended WAN_IN
R1(config-ext-nacl)# 10 deny ip 10.0.0.0 0.255.255.255 any log
R1(config-ext-nacl)# 20 deny ip 172.16.0.0 0.15.255.255 any log
R1(config-ext-nacl)# 30 deny ip 192.168.0.0 0.0.255.255 any log
R1(config-ext-nacl)# 40 deny ip 127.0.0.0 0.255.255.255 any log
R1(config-ext-nacl)# 50 deny ip 169.254.0.0 0.0.255.255 any log
R1(config-ext-nacl)# 60 permit tcp any 192.168.10.0 0.0.0.255 established
R1(config-ext-nacl)# 70 permit icmp any 192.168.10.0 0.0.0.255 echo-reply
R1(config-ext-nacl)# 80 deny ip any any log
R1(config-ext-nacl)# end
```

**4. Application à l'interface WAN.**
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group WAN_IN in
R1(config-if)# end
R1# show ip interface GigabitEthernet0/0
R1# show ip access-lists WAN_IN
```

Résultat attendu : `Inbound access list is WAN_IN` et huit ACE numérotées. ⚠️ N'appliquez pas l'ACL sur `Gi0/1` : l'ACE 30 refuserait les sources du LAN.

**5. Test du trafic légitime.** Depuis `PC-LAN`, ping vers `203.0.113.2` : succès. Depuis `PC-EXT`, ping vers `192.168.10.10` : échec.
```cisco
R1# show ip access-lists WAN_IN
R1# show logging
```

Résultat attendu : les compteurs des ACE 60 et 70 progressent ; l'ACE 80 incrémente pour la requête depuis `PC-EXT`. Le journal affiche `%SEC-6-IPACCESSLOGP`.

**6. Test d'usurpation.** Dans *IP Configuration* de `PC-EXT`, mettre `10.10.10.10`, masque `255.0.0.0`, passerelle `203.0.113.1` ; pinguer `192.168.10.10` ; rétablir l'adresse ensuite.
```cisco
R1# clear ip access-list counters WAN_IN
R1# show ip access-lists WAN_IN
R1# show logging
```

Résultat attendu : l'ACE 10 compte au moins un paquet refusé et le ping échoue ; les ACE 60 et 70 restent à zéro.

**7. uRPF et sauvegarde (facultatif).**
```cisco
R1(config)# ip cef
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip verify unicast reverse-path
R1(config-if)# end
R1# show ip interface GigabitEthernet0/0
R1# copy running-config startup-config
```

Résultat attendu : `IP verify source reachable-via RX` apparaît si l'image émulée prend en charge la fonction ; sinon, noter la limitation et conserver l'ACL comme seul filtre.

## Critères de réussite

- Ping LAN vers externe réussi, ping externe vers LAN refusé.
- Usurpation `10.10.10.10` bloquée par l'ACE 10.
- Compteurs et journal cohérents avec chaque test.
