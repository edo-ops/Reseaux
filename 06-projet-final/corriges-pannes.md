[← 26. TP final](26-tp-final.md) · [Sommaire](../README.md) · [Checklist de vérification →](verifier-tp.md)

---

# Corrigés des scénarios de panne — TP final

Ces corrigés répondent aux trois pannes volontaires du [chapitre 26](26-tp-final.md). Ne les lisez qu'après avoir tenté le diagnostic vous-même : la démarche compte autant que la commande de correction.

Rappel : sauvegardez le `.pkt` avant chaque manipulation et gardez une session **console** ouverte sur les routeurs (une ACL ou une mauvaise NAT peut couper SSH).

## Panne 1 — Voisin OSPF disparu après retrait du réseau du tunnel

### Symptôme

`R1# show ip ospf neighbor` ne renvoie rien. Le PC du site A ne ping plus `192.168.30.100`. Le tunnel, lui, est toujours `up/up`.

### Diagnostic

```text
R1# show ip ospf neighbor
R1# show ip ospf interface brief
R1# show ip protocols
R1# show ip route ospf
R1# show interfaces tunnel 0
R1# debug ip ospf adj
```

`show ip ospf interface brief` ne liste pas `Tunnel0` : OSPF n'a donc pas d'interface dans l'area pour établir l'adjacence. Le tunnel est monté, mais aucun hello n'est échangé dessus.

### Cause

La commande `no network 10.9.0.0 0.0.0.3 area 0` a supprimé le réseau du tunnel de la configuration OSPF. R1 et R2 ne peuvent plus devenir voisins, donc aucune route inter-sites n'est apprise.

### Correction

```text
R1(config)# router ospf 1
R1(config-router)# network 10.9.0.0 0.0.0.3 area 0
R1(config-router)# end
R1# show ip ospf neighbor
```

 Le voisin `2.2.2.2` doit passer en `FULL` en quelques secondes. Si le voisin reste en `INIT`/`2WAY`, vérifiez que le masque du `network` est bien `0.0.0.3` (`/30`) et que l'area est identique des deux côtés.

### Validation

```text
R1# show ip ospf neighbor        ! 2.2.2.2 FULL/DR ou FULL/DROTHER
R1# show ip route ospf           ! O 192.168.30.0/24 via 10.9.0.2
PC-user> ping 192.168.30.100     ! 0 % de perte
```

## Panne 2 — Trafic inter-sites traduit par le NAT

### Symptôme

`show interfaces tunnel 0` indique `up/up` et `show crypto ipsec sa` montre des paquets encapsulés, mais `PC-user` ne ping pas `PC-antenne`. `show ip nat translations` affiche des traductions dont la destination est `192.168.30.x`.

### Diagnostic

```text
R1# show ip nat translations
R1# show access-lists NAT-EXEMPT
R1# show ip nat statistics
R1# debug ip nat
```

Les compteurs de la première ligne `permit ip any any` augmentent : le trafic destiné au site B correspond à cette ligne avant d'atteindre les `deny`. L'ordre des lignes d'une ACL est donc en cause.

### Cause

Dans une ACL, les lignes sont évaluées **de haut en bas, jusqu'au premier match**. Une ligne `permit ip any any` placée avant les `deny` capture tout le trafic, y compris celui qui devait être exempté de NAT. Le paquet part alors sur `g0/0` avec l'IP WAN comme source au lieu d'emprunter le tunnel, et le trafic de retour ne sait pas où aller.

### Correction

Le plus simple est de reconstruire l'ACL dans le bon ordre :

```text
R1(config)# no ip access-list extended NAT-EXEMPT
R1(config)# ip access-list extended NAT-EXEMPT
R1(config-ext-nacl)# deny ip 192.168.10.0 0.0.0.255 192.168.30.0 0.0.0.255
R1(config-ext-nacl)# deny ip 192.168.20.0 0.0.0.255 192.168.30.0 0.0.0.255
R1(config-ext-nacl)# permit ip 192.168.10.0 0.0.0.255 any
R1(config-ext-nacl)# permit ip 192.168.20.0 0.0.0.255 any
```

Comme la `ip nat inside source list NAT-EXEMPT ... overload` référence l'ACL par son nom, il n'est pas nécessaire de supprimer la règle NAT : elle utilisera automatiquement la nouvelle version. Si rien ne change, forcez la remise à zéro du cache :

```text
R1# clear ip nat translation *
```

### Validation

```text
R1# show access-lists NAT-EXEMPT     ! les lignes deny doivent matcher le trafic inter-sites
R1# show ip nat translations         ! aucune traduction vers 192.168.30.x
PC-user> ping 192.168.30.100         ! 0 % de perte
PC-user> ping 8.8.8.8                ! le NAT vers Internet fonctionne toujours
```

Le dernier test est important : les lignes `deny` ne doivent exempter **que** le site B, pas tout Internet.

## Panne 3 — Plus de DHCP sur le site B

### Symptôme

`PC-antenne` affiche une adresse `169.254.x.x` (APIPA) ou aucune adresse. `PC-user`, sur le site A, reçoit bien la sienne du pool IOS de R1.

### Diagnostic

```text
R2# show running-config | include helper
R2# show ip interface g0/1
SW1# show ip dhcp snooping
PC-antenne> ipconfig /all
R1# show ip dhcp pool
```

Aucune ligne `ip helper-address` n'apparaît sous `g0/1`. En mode Simulation, la requête DHCP s'arrête à R2 : une diffusion (`255.255.255.255`) ne traverse pas un routeur.

### Cause

Le serveur DHCP est sur le VLAN 20 du site A (`192.168.20.10`). Sans agent relais sur l'interface `g0/1` de R2, la diffusion DORA du site B ne peut pas atteindre le serveur. La connectivité IP peut être bonne par ailleurs : ce sont bien les messages UDP 67/68 qui sont bloqués.

### Correction

```text
R2(config)# interface g0/1
R2(config-if)# ip helper-address 192.168.20.10
R2(config-if)# end
R2# show running-config | section interface g0/1
```

Le relais doit ensuite être joignable via le tunnel : vérifiez `show ip route 192.168.20.10` sur R2 (route OSPF par `10.9.0.1`) et l'ACL `OUTSIDE-IN`, qui ne doit pas bloquer le trafic LAN vers le tunnel.

Sur le poste, relancez la demande avec `ipconfig /renew` dans l'invite de commandes Packet Tracer.

### Validation

```text
PC-antenne> ipconfig /all          ! IP 192.168.30.100-200, passerelle .1, DNS 192.168.20.10
Serveur PT > Services > DHCP       ! une nouvelle entrée pour PC-antenne
R2# show ip dhcp binding           ! le cas échéant, bail appris côté routeur
PC-antenne> ping 192.168.20.10     ! 0 % de perte via le tunnel
```

## Méthode générale de dépannage

Quelle que soit la panne, suivez toujours le même ordre :

1. **Couche 1/2** : `show ip interface brief`, `show interfaces trunk`, `show vlan brief`. Une interface `down/down` rend toutes les autres vérifications inutiles.
2. **Couche 3 locale** : `show ip route`, `show ip interface`, adresse et passerelle du poste.
3. **Couche 3 distante** : `ping` puis `traceroute` pour localiser le saut qui casse.
4. **Services** : `show ip dhcp binding`, `show hosts`, `show ntp associations`.
5. **Sécurité** : `show access-lists`, `show ip nat translations`, `show crypto ipsec sa` — toujours **avant** de conclure à un bug de routage.
6. **Correction unique** : ne changez qu'une variable à la fois, re-testez, puis sauvegardez avec `copy running-config startup-config`.

---

[← 26. TP final](26-tp-final.md) · [Sommaire](../README.md) · [Checklist de vérification →](verifier-tp.md)
