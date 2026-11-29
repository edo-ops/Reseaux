[← 12. NTP et synchronisation du temps](../02-routage-services/12-ntp.md) · [Sommaire](../README.md) · [14. VPN : GRE et IPsec site-à-site →](14-vpn.md)

---

# 13. Sécurité par listes de contrôle d'accès (ACL)

## 13.1 Rôle et types

Une ACL est une liste ordonnée de `permit` et `deny` liée à une interface ou à une fonction (NAT, VPN, VTY). Le routeur parcourt les lignes de haut en bas : la première correspondance gagne ; sans correspondance, un **deny implicite** s'applique.

| Type | Numéros | Critères |
|---|---|---|
| Standard | 1–99, 1300–1399 | Adresse source seulement |
| Étendue | 100–199, 2000–2699 | Source, destination, protocole, port |
| Nommée | `ip access-list standard/extended NOM` | Identique, avec un nom lisible |

⚠️ Une ACL mal ordonnée coupe l'accès distant : gardez une session console ouverte et placez votre IP d'administration avant tout `deny`. Le masque générique est l'inverse du masque réseau (`0` = bit comparé, `255` = ignoré) : `0.0.0.255` pour un /24, `0.0.0.0` pour un hôte (`host x`), `0.0.0.0 255.255.255.255` pour `any`.

## 13.2 ACL standards

Une ACL standard se place près de la **destination** : elle ne connaît que la source et bloquerait trop tôt si elle était près de l'émetteur.

```bash
R1(config)# ip access-list standard MGMT
R1(config-std-nacl)# permit 192.168.10.0 0.0.0.255
R1(config-std-nacl)# deny any
R1(config)# line vty 0 4
R1(config-line)# access-class MGMT in
```

`access-class` protège l'accès aux lignes VTY ; il ne filtre pas le trafic qui traverse le routeur.

## 13.3 ACL étendues

```bash
R1(config)# ip access-list extended LAN_OUT
R1(config-ext-nacl)# permit icmp 192.168.10.0 0.0.0.255 any
R1(config-ext-nacl)# permit tcp 192.168.10.0 0.0.0.255 any eq 80
R1(config-ext-nacl)# permit tcp host 192.168.10.10 any eq 22
R1(config-ext-nacl)# deny ip any any log
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group LAN_OUT in
```

`in` filtre avant le routage, `out` après. `log` incrémente un compteur et envoie un message syslog. Supprimez une ligne avec `no <ligne exacte>`, puis réinsérez-la à la position voulue.

## 13.4 Anti-spoofing et uRPF

Sur l'interface vers Internet, refusez les adresses sources qui ne peuvent pas venir de ce côté : votre LAN, le loopback, les plages RFC 1918.

```bash
R1(config)# ip access-list extended WAN_IN
R1(config-ext-nacl)# deny ip 192.168.10.0 0.0.0.255 any
R1(config-ext-nacl)# deny ip 127.0.0.0 0.255.255.255 any
R1(config-ext-nacl)# deny ip 10.0.0.0 0.255.255.255 any
R1(config-ext-nacl)# deny ip 172.16.0.0 0.15.255.255 any
R1(config-ext-nacl)# permit icmp any 192.168.10.0 0.0.0.255
R1(config-ext-nacl)# deny ip any any log
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip access-group WAN_IN in
```

`ip verify unicast reverse-path` (ou `ip verify unicast source reachable-via rx` selon l'image IOS) fait la même vérification depuis la table de routage. ⚠️ En routage asymétrique, l'uRPF strict rejette du trafic légitime.

## 13.5 ZBFW en aperçu

La Zone-Based Firewall ajoute l'inspection avec état : `zone security INSIDE`, `zone security OUTSIDE`, `class-map type inspect`, `policy-map type inspect` avec `inspect`, puis `zone-pair security ZP source INSIDE destination OUTSIDE` et `service-policy type inspect PM_OUT` appliqués aux interfaces membres. Une interface en zone ne peut plus porter `ip access-group`. Packet Tracer ne prend pas en charge toute la syntaxe ZBFW : contentez-vous d'en reconnaître la structure.

## 13.6 Lab Packet Tracer

**Topologie** : R1 (2911) `G0/0 = 192.168.10.1/24` vers SW1 (2960) et PC1 `192.168.10.10/24` (passerelle `.1`) ; `G0/1 = 203.0.113.1/30` vers Server1 `203.0.113.2/30` qui simule Internet.

```text
PC1 ── Fa0/1 ── SW1 2960 ── Gi0/1 ── G0/0 R1 2911 G0/1 ── Server1
         LAN 192.168.10.0/24              WAN 203.0.113.0/30
```

Configuration complète de R1 :

```bash
enable
configure terminal
hostname R1
ip domain-name tp.lan
crypto key generate rsa modulus 1024
username admin secret Cisco123
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/1
 ip address 203.0.113.1 255.255.255.252
 no shutdown
ip route 0.0.0.0 0.0.0.0 GigabitEthernet0/1
line vty 0 4
 login local
 transport input ssh
write memory
```

Configuration de SW1 et des ACL (à taper **console ouverte**) :

```bash
SW1(config)# vlan 10
SW1(config)# interface range Fa0/1-3
SW1(config-if-range)# switchport mode access
SW1(config-if-range)# switchport access vlan 10
SW1(config)# interface Gi0/1
SW1(config-if)# switchport access vlan 10
R1(config)# ip access-list extended LAN_OUT
R1(config-ext-nacl)# permit tcp host 192.168.10.10 any eq 22
R1(config-ext-nacl)# permit icmp 192.168.10.0 0.0.0.255 any
R1(config-ext-nacl)# permit tcp 192.168.10.0 0.0.0.255 any eq 80
R1(config-ext-nacl)# deny ip any any log
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group LAN_OUT in
```

Vérifications et résultats attendus :

```text
R1# show ip interface GigabitEthernet0/0 | include access list
  Inbound access list is LAN_OUT
R1# show access-lists
Extended IP access list LAN_OUT
    10 permit tcp host 192.168.10.10 any eq 22 (12 matches)
    40 deny ip any any log
PC1> ping 203.0.113.2
Success rate is 100 percent (5/5)
PC1> telnet 203.0.113.2
% Connection timed out
```

## 13.7 Dépannage

| Symptôme | Cause probable | Commande |
|---|---|---|
| Plus d'accès SSH | ACL sans `permit` pour l'admin | Console, `show ip interface` |
| Trafic bloqué sans correspondance | `deny` implicite ou mauvais ordre | `show access-lists` et compteurs |
| Anti-spoofing inefficace | ACL en `out` sur le WAN | `show ip interface GigabitEthernet0/1` |

Une ACL se relit toujours de haut en bas : vérifiez les numéros de ligne avant de conclure à une panne de routage.

---

[← 12. NTP et synchronisation du temps](../02-routage-services/12-ntp.md) · [Sommaire](../README.md) · [14. VPN : GRE et IPsec site-à-site →](14-vpn.md)
