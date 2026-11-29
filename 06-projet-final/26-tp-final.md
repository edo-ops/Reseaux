[← 25. Pour aller plus loin](../05-reference-pratique/25-aller-plus-loin.md) · [Sommaire](../README.md) · [Corrigés des exercices](../05-reference-pratique/corriges-exercices.md) · [Corrigés des pannes](corriges-pannes.md) · [Checklist](verifier-tp.md)

---

# 26. TP final — Réseau d'entreprise multi-sites (Packet Tracer)

## 26.1 Objectif

Construire dans **Cisco Packet Tracer** un réseau d'entreprise complet : deux sites reliés par un **tunnel GRE protégé par IPsec**, deux VLAN sur le site principal, des services centralisés (DNS, DHCP, NTP, HTTP/FTP), du **routage OSPF**, du **NAT/PAT**, un **pare-feu par ACL** et le **durcissement** des équipements. Ce TP synthétise les chapitres 1 à 25.

```text
                    Routeur ISP / « Internet »
                       boucle 8.8.8.8/32
                      ┌──────────────┐
         192.0.2.2/30 │    ISP       │ 198.51.100.2/30
                      └──┬───────┬───┘
             192.0.2.1/30│       │198.51.100.1/30
                    ┌────┴───┐ ┌──┴─────┐
                    │   R1   │ │   R2   │  Site B
                    │ g0/1   │ │ g0/1   │  192.168.30.1/24
                    └───┬────┘ └───┬────┘
        tunnel GRE/IPsec 10.9.0.0/30
                        │
     trunk 802.1Q       │                    ┌────────────┐
   ┌────────────────────┴──────────────┐     │ PC-antenne │
   │              SW1 (2960)           │     │ .100 (DHCP)│
   │ f0/1 trunk   f0/2 VLAN10 f0/3 V20 │     └────────────┘
   └──┬──────────────┬─────────────────┘
 ┌────┴─────┐   ┌────┴──────────────┐
 │ PC-user  │   │ Server PT .10     │
 │ .100     │   │ DNS DHCP NTP HTTP │
 │ (DHCP)   │   │ FTP               │
 └──────────┘   └───────────────────┘
```

| Équipement | Rôle | Adresses |
|---|---|---|
| `ISP` | Simule Internet, boucle `8.8.8.8` | `192.0.2.2/30`, `198.51.100.2/30` |
| `R1` | Routeur site A, NAT, pare-feu, VPN, OSPF | `g0/0 192.0.2.1/30`, `g0/1.10 192.168.10.1/24`, `g0/1.20 192.168.20.1/24`, `Tu0 10.9.0.1/30` |
| `SW1` | Switch 2960, trunk + VLAN 10/20 | management non requis |
| `Server` | DNS, DHCP, NTP, HTTP, FTP | `192.168.20.10/24`, passerelle `.1` |
| `PC-user` | Client VLAN 10 | DHCP `192.168.10.100-200` |
| `R2` | Routeur site B, NAT, VPN, OSPF | `g0/0 198.51.100.1/30`, `g0/1 192.168.30.1/24`, `Tu0 10.9.0.2/30` |
| `PC-antenne` | Client site B | DHCP relay `192.168.30.100-200` |

> ⚠️ Sauvegardez le fichier `.pkt` avant d'appliquer les ACL et le crypto map. Une ACL trop stricte sur `g0/0` coupe le SSH d'administration et le tunnel.

## 26.2 Prérequis Packet Tracer

- Cisco Packet Tracer 8.x, 3 routeurs **2911**, 1 switch **2960**, 2 PC, 1 **Server** générique.
- Câbles straight-through entre équipements de types différents, crossover ou auto entre PC/switch selon l'onglet du câble.
- Adaptez les noms d'interfaces si vous utilisez un autre modèle : `show ip interface brief` donne la liste exacte.

## 26.3 Étape 1 — Configuration de base

Sur chaque routeur :

```text
Router> enable
Router# configure terminal
Router(config)# hostname R1
R1(config)# no ip domain-lookup
R1(config)# line con 0
R1(config-line)# logging synchronous
R1(config-line)# exec-timeout 0 0
R1(config-line)# exit
R1(config)# enable secret Cisco123
```

Répétez avec `R2` et `ISP`. Sur `ISP` :

```text
ISP(config)# interface g0/0
ISP(config-if)# ip address 192.0.2.2 255.255.255.252
ISP(config-if)# no shutdown
ISP(config-if)# interface g0/1
ISP(config-if)# ip address 198.51.100.2 255.255.255.252
ISP(config-if)# no shutdown
ISP(config-if)# interface g0/2
ISP(config-if)# ip address 203.0.113.1 255.255.255.0
ISP(config-if)# no shutdown
ISP(config-if)# interface loopback 0
ISP(config-if)# ip address 8.8.8.8 255.255.255.255
ISP(config)# ip route 192.168.10.0 255.255.255.0 192.0.2.1
ISP(config)# ip route 192.168.20.0 255.255.255.0 192.0.2.1
ISP(config)# ip route 192.168.30.0 255.255.255.0 198.51.100.1
```

Sur `R1` :

```text
R1(config)# interface g0/0
R1(config-if)# ip address 192.0.2.1 255.255.255.252
R1(config-if)# no shutdown
R1(config-if)# description WAN_VERS_ISP
R1(config)# interface g0/1
R1(config-if)# no shutdown
R1(config-if)# interface g0/1.10
R1(config-subif)# encapsulation dot1q 10
R1(config-subif)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# interface g0/1.20
R1(config-subif)# encapsulation dot1q 20
R1(config-subif)# ip address 192.168.20.1 255.255.255.0
```

Sur `R2` : `g0/0` en `198.51.100.1/30`, `g0/1` en `192.168.30.1/24`, `no shutdown` sur les deux.

## 26.4 Étape 2 — VLAN et trunk sur SW1

```text
Switch(config)# hostname SW1
SW1(config)# vlan 10
SW1(config-vlan)# name Utilisateurs
SW1(config)# vlan 20
SW1(config-vlan)# name Serveurs
SW1(config)# interface f0/1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk allowed vlan 10,20
SW1(config)# interface range f0/2
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# spanning-tree portfast
SW1(config)# interface f0/3
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 20
SW1(config-if)# spanning-tree portfast
```

Vérifications :

```text
SW1# show vlan brief
SW1# show interfaces trunk
R1# show ip interface brief
R1# show vlans
```

`f0/1` doit être trunk et `g0/1.10`/`g0/1.20` doivent être `up/up`.

## 26.5 Étape 3 — Services sur le serveur Packet Tracer

Sur le **Server** (onglet **Desktop → IP Configuration**) : IP `192.168.20.10`, masque `255.255.255.0`, passerelle `192.168.20.1`, DNS `192.168.20.10`.

Onglet **Services** :

- **DNS** : activer, créer `srv.siege.lan` → `192.168.20.10` (A), `www.siege.lan` → `192.168.20.10` (A), `web.siege.lan` → CNAME de `www.siege.lan`. Ajouter un forwarder `8.8.8.8` si disponible.
- **DHCP** : activer, pool `VLAN30`, default gateway `192.168.30.1`, DNS `192.168.20.10`, début `192.168.30.100`, taille 100, TTL 12 h.
- **NTP** : activer (Stratum 3).
- **HTTP** et **FTP** : activer pour la publication et les tests.

DHCP pour le VLAN 10 **via le routeur IOS** (le serveur PT ne gère pas le relais vers un autre VLAN) :

```text
R1(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.99
R1(config)# ip dhcp pool VLAN10
R1(dhcp-config)# network 192.168.10.0 255.255.255.0
R1(dhcp-config)# default-router 192.168.10.1
R1(dhcp-config)# dns-server 192.168.20.10
R1(dhcp-config)# domain-name siege.lan
R1(dhcp-config)# lease 0 12
```

Pour le site B, relais vers le serveur PT :

```text
R2(config)# interface g0/1
R2(config-if)# ip helper-address 192.168.20.10
```

Vérifications : `R1# show ip dhcp binding`, `R2# show ip dhcp binding`, `show ip dhcp pool` sur le routeur et sur le serveur, et `ipconfig /all` sur les PC (invite PT).

## 26.6 Étape 4 — Tunnel GRE et IPsec site-à-site

Sur `R1` :

```text
R1(config)# interface tunnel 0
R1(config-if)# ip address 10.9.0.1 255.255.255.252
R1(config-if)# tunnel source 192.0.2.1
R1(config-if)# tunnel destination 198.51.100.1
R1(config-if)# tunnel mode gre ip
R1(config-if)# ip mtu 1400
R1(config-if)# ip tcp adjust-mss 1360
```

Sur `R2` : symétrique avec `10.9.0.2`, `tunnel source 198.51.100.1`, `tunnel destination 192.0.2.1`.

Protection IPsec du trafic GRE :

```text
R1(config)# crypto isakmp policy 10
R1(config-isakmp)# encr aes
R1(config-isakmp)# hash sha
R1(config-isakmp)# authentication pre-share
R1(config-isakmp)# group 2
R1(config)# crypto isakmp key CISCO123 address 198.51.100.1
R1(config)# crypto ipsec transform-set TS-AES esp-aes esp-sha-hmac
R1(config)# access-list 101 permit gre host 192.0.2.1 host 198.51.100.1
R1(config)# crypto map VPN-MAP 10 ipsec-isakmp
R1(config-crypto-map)# set peer 198.51.100.1
R1(config-crypto-map)# set transform-set TS-AES
R1(config-crypto-map)# match address 101
R1(config)# interface g0/0
R1(config-if)# crypto map VPN-MAP
```

Sur `R2`, inverser les adresses dans la clé, l'ACL et le peer. Vérifications :

```text
R1# show interfaces tunnel 0
R1# ping 10.9.0.2
R1# show crypto isakmp sa
R1# show crypto ipsec sa
R1# show crypto map
```

`show interfaces tunnel 0` doit indiquer `up/up` ; le ping génère le handshake ISAKMP puis les SA IPsec.

## 26.7 Étape 5 — Routage OSPF et NAT

OSPF sur le tunnel et les LAN (area 0) :

```text
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# network 10.9.0.0 0.0.0.3 area 0
R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
R1(config-router)# network 192.168.20.0 0.0.0.255 area 0
R1(config-router)# passive-interface g0/1.10
R1(config-router)# passive-interface g0/1.20
R1(config)# ip route 0.0.0.0 0.0.0.0 192.0.2.2
```

Sur `R2` : `router-id 2.2.2.2`, réseaux `10.9.0.0/30` et `192.168.30.0/24`, plus `ip route 0.0.0.0 0.0.0.0 198.51.100.2`.

⚠️ Ne pas annoncer les réseaux WAN dans OSPF : le tunnel doit rester le seul chemin inter-sites.

NAT/PAT avec exemption vers l'autre site :

```text
R1(config)# ip access-list extended NAT-EXEMPT
R1(config-ext-nacl)# deny ip 192.168.10.0 0.0.0.255 192.168.30.0 0.0.0.255
R1(config-ext-nacl)# deny ip 192.168.20.0 0.0.0.255 192.168.30.0 0.0.0.255
R1(config-ext-nacl)# permit ip 192.168.10.0 0.0.0.255 any
R1(config-ext-nacl)# permit ip 192.168.20.0 0.0.0.255 any
R1(config)# ip nat inside source list NAT-EXEMPT interface g0/0 overload
R1(config)# interface g0/1.10
R1(config-if)# ip nat inside
R1(config-if)# interface g0/1.20
R1(config-if)# ip nat inside
R1(config-if)# interface g0/0
R1(config-if)# ip nat outside
```

Sur `R2`, même principe avec `NAT-EXEMPT` vers `192.168.10.0` et `192.168.20.0`. Sans les lignes `deny`, le trafic inter-sites serait traduit en IP WAN et le tunnel ne porterait plus les adresses LAN.

Publication HTTP (optionnel) :

```text
R1(config)# ip nat inside source static tcp 192.168.20.10 80 192.0.2.1 8080 extendable
```

Vérifications : `show ip ospf neighbor`, `show ip route ospf`, `show ip nat translations`, `show ip protocols`.

## 26.8 Étape 6 — Pare-feu et durcissement

ACL sur le WAN de `R1` :

```text
R1(config)# ip access-list extended OUTSIDE-IN
R1(config-ext-nacl)# permit udp any host 192.0.2.1 eq 500
R1(config-ext-nacl)# permit esp any host 192.0.2.1
R1(config-ext-nacl)# permit gre any host 192.0.2.1
R1(config-ext-nacl)# permit icmp any host 192.0.2.1
R1(config-ext-nacl)# permit tcp any host 192.0.2.1 eq 8080
R1(config-ext-nacl)# deny ip any any log
R1(config)# interface g0/0
R1(config-if)# ip access-group OUTSIDE-IN in
```

Sur `R2`, ACL équivalente avec son IP WAN et sans la ligne `tcp 8080` si aucun service n'est publié. ⚠️ Vérifiez que les lignes UDP 500 / ESP / GRE sont bien avant le `deny`, sinon le VPN meurt.

Durcissement sur les trois routeurs et le switch :

```text
R1(config)# ip domain-name siege.lan
R1(config)# crypto key generate rsa modulus 1024
R1(config)# ip ssh version 2
R1(config)# username admin secret Cisco123
R1(config)# service password-encryption
R1(config)# login block-for 60 attempts 3 within 30
R1(config)# line vty 0 4
R1(config-line)# login local
R1(config-line)# transport input ssh

SW1(config)# ip dhcp snooping
SW1(config)# ip dhcp snooping vlan 10,20
SW1(config)# interface f0/1
SW1(config-if)# ip dhcp snooping trust
SW1(config)# interface f0/2
SW1(config-if)# switchport port-security
SW1(config-if)# switchport port-security maximum 2
SW1(config-if)# switchport port-security mac-address sticky
SW1(config)# ip arp inspection vlan 10,20
SW1(config)# interface f0/1
SW1(config-if)# ip arp inspection trust
```

Vérifications : `show access-lists`, `show ip interface g0/0`, `show ip ssh`, `show ip dhcp snooping`, `show port-security interface f0/2`.

## 26.9 Checklist de validation

Toutes les commandes sont à lancer depuis le **CLI des équipements Packet Tracer** ; la [checklist détaillée](verifier-tp.md) reprend les résultats attendus. Pour les tests « PC externe », connectez une PC au port `g0/2` de l'ISP en `203.0.113.10/24`, passerelle `203.0.113.1`, ou utilisez directement l'ISP comme source de diagnostic.

| Test | Depuis | Commande | Résultat attendu |
|---|---|---|---|
| VLAN 10 | `R1` | `show ip interface brief` | `g0/1.10` et `.20` en `up/up` |
| Trunk | `SW1` | `show interfaces trunk` | VLAN 10,20 autorisés sur `f0/1` |
| DHCP site A | `PC-user` | `ipconfig /all` | `192.168.10.100-200`, passerelle `.1`, DNS `.10` |
| DHCP site B | `PC-antenne` | `ipconfig /all` | `192.168.30.100-200` via le relais |
| DNS | `PC-user` | `nslookup srv.siege.lan` | `192.168.20.10` |
| Tunnel | `R1` | `show interfaces tunnel 0` | `up/up`, `10.9.0.1` |
| IPsec | `R1` | `show crypto ipsec sa` | SA actives, paquets encapsulés |
| OSPF | `R1` | `show ip ospf neighbor` | voisin `2.2.2.2` en `FULL` |
| Inter-sites | `PC-user` | `ping 192.168.30.100` | 0 % perte via `Tu0` |
| Internet | `PC-user` | `ping 8.8.8.8` | 0 % perte via NAT |
| HTTP interne | `PC-user` | navigateur vers `http://www.siege.lan` | page du serveur PT |
| HTTP publié | PC externe | `http://192.0.2.1:8080` | page du serveur |
| **WAN : DNS fermé** | PC externe | ping/accès direct à `192.168.20.10` | échec |
| **WAN : DHCP fermé** | PC externe | tentative de bail DHCP | échec |
| Sécurité L2 | `SW1` | `show port-security interface f0/2` | 1 adresse sticky, 0 violation |

Les tests **WAN** prouvent que les services internes ne sont pas exposés : seul le port 8080 publié doit répondre depuis l'extérieur.

## 26.10 Scénarios de panne

Trois pannes à reproduire puis à réparer sans lire les corrigés :

1. Retirez `10.9.0.0/30` du `network` OSPF sur `R1` (`no network …`) : `show ip ospf neighbor` devient vide et le ping inter-sites échoue.
2. Ajoutez `permit ip any any` **avant** les lignes `deny` de `NAT-EXEMPT` : le trafic vers le site B est traduit, le tunnel monte mais les PC ne se pinguent plus.
3. Retirez le `ip helper-address` de `R2` : `PC-antenne` n'obtient plus d'adresse du serveur PT.

Corrigés détaillés : [`corriges-pannes.md`](corriges-pannes.md).

## 26.11 Livrables attendus

1. Fichier `.pkt` avec la topologie complète et les configurations sauvegardées (`copy running-config startup-config`).
2. Plan d'adressage et tableau VLAN/interfaces.
3. Configurations commentées des trois routeurs et du switch (`show running-config`).
4. Captures des commandes `show` de la checklist, avec les résultats attendus annotés.
5. Section incidents : cause, commande de diagnostic, correction retenue.
6. Une amélioration justifiée : HSRP, EIGRP en secours, SNMP/syslog, QoS voix.

## 26.12 Dépannage rapide

| Symptôme | Cause probable | Vérification |
|---|---|---|
| `g0/1.10` down/down | trunk absent sur `f0/1` ou `no shutdown` manquant sur `g0/1` | `show interfaces trunk`, `show ip interface brief` |
| PC sans adresse | pool DHCP mal configuré ou helper absent | `show ip dhcp binding`, `show ip dhcp pool` |
| Tunnel down | source/destination erronées, WAN down | `show interfaces tunnel 0`, `show ip interface brief` |
| ISAKMP sans SA | clé pré-partagée ou peer différent | `show crypto isakmp sa`, `debug crypto isakmp` |
| Voisin OSPF absent | network omis sur le tunnel, timer/area différents | `show ip ospf neighbor`, `show ip ospf interface brief` |
| Inter-sites KO mais tunnel up | NAT sur le trafic du tunnel | `show ip nat translations`, `show access-lists NAT-EXEMPT` |
| Plus de SSH après ACL | UDP 500/ESP/GRE ou SSH interdit | console PT, `show access-lists OUTSIDE-IN` |

## 26.13 Bonus

- Remplacer le GRE/IPsec par un **DMVPN** (phase 1/2/3) ou un tunnel **IPsec direct**.
- Ajouter un second routeur sur le site A et configurer **HSRP** avec `track`.
- Remplacer OSPF par **EIGRP** puis comparer la convergence.
- Activer **SNMP** et **syslog** vers le serveur PT, puis observer `show logging`.
- Ajouter un **plan QoS** avec `class-map`/`policy-map` pour la voix.
- Refaire le TP avec un plan d'adressage IPv6 (`2001:DB8:...`) et OSPFv3.

---

[← 25. Pour aller plus loin](../05-reference-pratique/25-aller-plus-loin.md) · [Sommaire](../README.md) · [Corrigés des exercices](../05-reference-pratique/corriges-exercices.md) · [Corrigés des pannes](corriges-pannes.md) · [Checklist](verifier-tp.md)
