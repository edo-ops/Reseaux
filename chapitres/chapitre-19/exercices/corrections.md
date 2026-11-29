# 19. Exercices — corrigés détaillés

Retour aux [questions](questions.md).

## Correction 1 — Wildcard et portée

Les adresses `192.168.20.0` à `192.168.20.15` correspondent au préfixe `/28`, masque `255.255.255.240`. Le wildcard est le complément : `0.0.0.15`. La chaîne IOS est donc `192.168.20.0 0.0.0.15`.

Avec `192.168.20.0 0.0.0.255`, l'ACL couvre les 256 adresses du `/24`, y compris `192.168.20.200` qui ne doit pas être concernée. Le wildcard `0.0.0.15` n'autorise les bits de poids faible du dernier octet à varier que sur quatre positions, ce qui délimite exactement seize adresses.

## Correction 2 — Ordre des entrées

Le paquet est autorisé par l'ACE 10. Le routeur s'arrête à la première correspondance : l'ACE 20 n'est jamais atteinte et aucune journalisation n'a lieu. C'est l'illustration directe du principe *first match*.

Pour corriger sans débrancher l'ACL, on modifie la liste en place :

```cisco
R1(config)# ip access-list extended NOM_ACL
R1(config-ext-nacl)# no 10
R1(config-ext-nacl)# 10 deny ip 10.0.0.0 0.255.255.255 any log
R1(config-ext-nacl)# 15 permit ip any any
R1(config-ext-nacl)# end
```

L'entrée large est déplacée après l'entrée spécifique. On vérifie avec `show ip access-lists NOM_ACL`, puis on confirme que le compteur de l'ACE 10 s'incrémente.

## Correction 3 — Anti-spoofing

```cisco
R1(config)# ip access-list extended WAN_IN
R1(config-ext-nacl)# 10 deny ip 10.0.0.0 0.255.255.255 any log
R1(config-ext-nacl)# 20 deny ip 172.16.0.0 0.15.255.255 any log
R1(config-ext-nacl)# 30 deny ip 192.168.0.0 0.0.255.255 any log
R1(config-ext-nacl)# 40 deny ip 127.0.0.0 0.255.255.255 any log
R1(config-ext-nacl)# 50 deny ip 169.254.0.0 0.0.255.255 any log
R1(config-ext-nacl)# 60 deny ip any any log
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group WAN_IN in
```

Le wildcard `0.15.255.255` couvre l'ensemble `172.16.0.0/12`. La règle finale avec `log` rend visible tout trafic non prévu. Un réseau réel ajouterait aussi les préfixes de documentation, la plage CGNAT et les adresses multicast selon le contexte de l'interface.

## Correction 4 — uRPF

En mode strict, le paquet est abandonné : la route de retour vers `198.51.100.7` sort par `Gi0/1`, alors que le paquet est reçu sur `Gi0/0`. En mode loose, la simple existence d'une route valide dans la table suffit ; le paquet est donc accepté, sous réserve des ACL éventuelles.

Le mode strict rejette à tort le trafic d'un client multihomé dont la route de retour optimale passe par une autre interface que celle d'entrée : c'est le cas d'un routage asymétrique. On emploie alors le mode loose, ou on renonce à l'uRPF sur cette interface.

## Correction 5 — Zone-based firewall

Les objets à créer, dans l'ordre, sont :

1. Les zones `INSIDE` et `OUTSIDE` avec `zone security`.
2. Une `class-map type inspect match-any` qui associe `match protocol http` et `match protocol https`.
3. Une `policy-map type inspect` avec `class type inspect` puis l'action `inspect` ; la classe `class-default` reçoit `drop log`.
4. Le `zone-pair security` de source `INSIDE` vers destination `OUTSIDE`, auquel on attache la politique avec `service-policy type inspect`.
5. L'appartenance des interfaces aux zones avec `zone-member security`.

```cisco
R1(config)# zone security INSIDE
R1(config)# zone security OUTSIDE
R1(config)# class-map type inspect match-any CM_WEB
R1(config-cmap)# match protocol http
R1(config-cmap)# match protocol https
R1(config)# policy-map type inspect PM_WEB
R1(config-pmap)# class type inspect CM_WEB
R1(config-pmap-c)# inspect
R1(config-pmap)# class class-default
R1(config-pmap-c)# drop log
R1(config)# zone-pair security ZP_IO source INSIDE destination OUTSIDE
R1(config-sec-zone-pair)# service-policy type inspect PM_WEB
R1(config)# interface GigabitEthernet0/1
R1(config-if)# zone-member security INSIDE
R1(config)# interface GigabitEthernet0/0
R1(config-if)# zone-member security OUTSIDE
```

Un second zone-pair n'est pas nécessaire pour les réponses, car l'action `inspect` crée une entrée d'état : le trafic de retour correspondant à une session autorisée est laissé passer automatiquement. Un zone-pair inverse ne serait utile que pour des connexions initiées depuis `OUTSIDE`.
