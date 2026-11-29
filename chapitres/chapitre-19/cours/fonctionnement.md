# 19. Filtrage avancé et pare-feu Cisco — fonctionnement

## 1. ACL étendue nommée et application

Le scénario place le LAN `192.168.10.0/24` derrière `Gi0/1` de R1 et le WAN derrière `Gi0/0`. L'ACL autorise les réponses des sessions ouvertes depuis le LAN, puis rejette le reste. Les numéros explicites garantissent l'ordre d'évaluation ; `established` ne correspond qu'aux segments TCP à indicateur ACK ou RST.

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
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group WAN_IN in
```

⚠️ Le `deny ip any any` implicite est remplacé ici par l'ACE 80, qui journalise. ⚠️ L'ACL doit être appliquée sur `Gi0/0` en direction `in` : sur `Gi0/1`, les sources du LAN seraient refusées par l'ACE 30.

## 2. Observation des compteurs et des journaux

```cisco
R1# show ip access-lists WAN_IN
    10 deny ip 10.0.0.0 0.255.255.255 any log (3 matches)
    80 deny ip any any log (1 match)
R1# show logging
*Nov 29 10:12:05: %SEC-6-IPACCESSLOGP: list WAN_IN denied tcp 203.0.113.10(1042) -> 192.168.10.10(23), 1 packet
R1# clear ip access-list counters WAN_IN
```

Un compteur incrémenté prouve que l'ACE est traversée. Si l'ACE finale augmente, le trafic attendu n'a pas été autorisé avant.

## 3. Validation unicast reverse-path

La commande s'applique à l'interface d'entrée et consulte la FIB : l'ACL juge l'adresse source, l'uRPF juge la route de retour.

```cisco
R1(config)# ip cef
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip verify unicast reverse-path
R1# show ip interface GigabitEthernet0/0
```

⚠️ Sur certains modèles émulés par Packet Tracer, la commande est acceptée sans reproduire la vérification stricte. Le TP retient donc le rejet par l'ACL et l'incrément du journal.

## 4. Modifier une ACL en service

Les entrées nommées ont des numéros de séquence : on supprime une ACE avec `no <numéro>`, puis on la réinsère avec un numéro libre.

```cisco
R1(config)# ip access-list extended WAN_IN
R1(config-ext-nacl)# no 70
R1(config-ext-nacl)# 65 permit icmp any 192.168.10.0 0.0.0.255 echo-reply
R1(config-ext-nacl)# end
```

⚠️ Une entrée ajoutée sans numéro reçoit le numéro maximal plus dix et reste après la règle finale. ⚠️ Supprimer l'ACL alors qu'elle est appliquée laisse parfois passer tout le trafic : retirez d'abord `ip access-group`.

## 5. Aperçu de la politique d'inspection ZBFW

Cette configuration illustre la logique du pare-feu de zone ; elle n'est pas exigée dans le TP Packet Tracer.

```cisco
R1(config)# class-map type inspect match-any CM_WEB
R1(config-cmap)# match protocol http
R1(config)# policy-map type inspect PM_WEB
R1(config-pmap)# class type inspect CM_WEB
R1(config-pmap-c)# inspect
R1(config)# zone security INSIDE
R1(config)# zone security OUTSIDE
R1(config)# zone-pair security ZP_IO source INSIDE destination OUTSIDE
R1(config-sec-zone-pair)# service-policy type inspect PM_WEB
R1(config)# interface GigabitEthernet0/1
R1(config-if)# zone-member security INSIDE
```

La correspondance `match protocol` repose sur NBAR. ⚠️ Une interface sans zone n'est pas protégée, et un changement de zone interrompt les sessions actives.
