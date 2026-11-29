[← 22. Mesurer et diagnostiquer les performances](../04-avance/22-performance.md) · [Sommaire](../README.md) · [24. Exercices Packet Tracer →](24-exercices.md)

---

# 23. Aide-mémoire Cisco IOS et Packet Tracer

Récapitulatif des commandes IOS vues dans le cours. Les `|` littéraux dans les tableaux sont échappés (`\|`).

## 23.1 Modes de commande IOS

```text
Switch> enable                          ! mode EXEC privilégié
Switch# configure terminal              ! mode configuration globale
Switch(config)# interface g0/0          ! mode configuration d'interface
Switch(config-if)# exit                 ! retour au mode supérieur
Switch(config)# end                     ! retour direct au mode privilégié
Switch# copy running-config startup-config   ! sauvegarde (write memory)
Switch# show running-config             ! configuration active
Switch# reload                          ! redémarrage (après sauvegarde)
Switch# ?                               ! aide contextuelle
Switch# show ip interface brief         ! la plupart des commandes show sont utilisables ici
```

`Ctrl+Z` équivaut à `end`. `no <commande>` annule une configuration. Les `!` sont des commentaires dans les fichiers de configuration.

## 23.2 Interfaces et adressage

```text
Router(config)# interface gigabitEthernet 0/0
Router(config-if)# ip address 192.168.1.1 255.255.255.0
Router(config-if)# no shutdown
Router(config-if)# description Lien_WAN
Router(config-if)# speed 100
Router(config-if)# duplex full
```

| Préfixe | Masque | Utilisables |
|---|---|---|
| `/24` | 255.255.255.0 | 254 |
| `/25` | 255.255.255.128 | 126 |
| `/26` | 255.255.255.192 | 62 |
| `/27` | 255.255.255.224 | 30 |
| `/28` | 255.255.255.240 | 14 |
| `/30` | 255.255.255.252 | 2 (lien point à point) |

```text
show ip interface brief                 ! état UP/DOWN et adresses
show interfaces g0/0                    ! détails, compteurs, erreurs
show interfaces status                  ! sur switch
show ip interface g0/0                  ! MTU, proxy ARP, ACL
```

## 23.3 VLAN, trunk, STP et sécurité L2

```text
Switch(config)# vlan 10
Switch(config-vlan)# name Utilisateurs
Switch(config)# interface f0/1
Switch(config-if)# switchport mode access
Switch(config-if)# switchport access vlan 10

Switch(config)# interface g0/1
Switch(config-if)# switchport mode trunk
Switch(config-if)# switchport trunk allowed vlan 10,20
Switch(config-if)# switchport trunk native vlan 99

Switch(config-if)# spanning-tree portfast
Switch(config-if)# spanning-tree bpduguard enable
```

```text
show vlan brief
show interfaces trunk
show interfaces f0/1 switchport
show spanning-tree
show spanning-tree vlan 10
show mac address-table
show mac address-table dynamic vlan 10
```

```text
! Port-security
Switch(config-if)# switchport port-security
Switch(config-if)# switchport port-security maximum 2
Switch(config-if)# switchport port-security violation restrict
Switch(config-if)# switchport port-security mac-address sticky
show port-security interface f0/1
show port-security address
```

## 23.4 ARP, TCP, UDP, ICMP et MTU

```text
show arp                                ! cache ARP (sur switch aussi)
clear arp-cache
show ip traffic                         ! compteurs IP/ICMP/TCP/UDP
show tcp brief                          ! sessions TCP du routeur
show ip sockets                         ! ports UDP ouverts par l'équipement
show ip interface g0/0 | include MTU    ! attention : le | est un filtre IOS, pas Markdown

Router(config-if)# ip mtu 1400
Router(config-if)# ip tcp adjust-mss 1360
Router# ping 192.168.1.1
Router# ping                            ! ping étendu : taille, répétitions, DF
Router# traceroute 8.8.8.8
debug ip icmp
debug arp
undebug all
```

## 23.5 Routage statique et dynamique

```text
ip route 10.10.0.0 255.255.0.0 192.168.1.1
ip route 0.0.0.0 0.0.0.0 192.168.1.1
ip route 192.168.5.0 255.255.255.0 g0/0    ! interface sortante
no ip route 10.10.0.0 255.255.0.0

router rip
 version 2
 network 192.168.1.0
 no auto-summary

router ospf 1
 network 192.168.1.0 0.0.0.255 area 0
 passive-interface g0/1
 router-id 1.1.1.1

router eigrp 100
 network 192.168.1.0 0.0.0.255

router bgp 65001
 neighbor 192.0.2.2 remote-as 65002
 network 10.0.0.0 mask 255.0.0.0
```

```text
show ip route
show ip route static
show ip route ospf
show ip route 10.10.5.5
show ip protocols
show ip ospf neighbor
show ip ospf database
show ip ospf interface brief
show ip rip database
show ip bgp summary
clear ip ospf process                   ! après changement de router-id
```

AD par défaut : connecté `0`, statique `1`, EIGRP `90`, OSPF `110`, RIP `120`, BGP `20`/`200`.

## 23.6 NAT

```text
interface g0/1
 ip nat inside
interface g0/0
 ip nat outside

ip access-list standard NAT-INSIDE
 permit 192.168.10.0 0.0.0.255
ip nat inside source list NAT-INSIDE interface g0/0 overload

ip nat inside source static tcp 192.168.20.10 80 interface g0/0 8080
```

```text
show ip nat translations
show ip nat statistics
show ip nat translations verbose
clear ip nat translation *
debug ip nat
```

## 23.7 DNS, DHCP et NTP

```text
! Serveur Packet Tracer : activer les services DNS / DHCP / NTP / HTTP dans l'onglet Services
Router(config)# ip name-server 192.168.20.10
Router(config)# ip domain-name siege.lan
Router(config)# ip host srv.siege.lan 192.168.20.10
Router(config)# ip dns server
show hosts

ip dhcp excluded-address 192.168.10.1 192.168.10.99
ip dhcp pool VLAN10
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.20.10
 domain-name siege.lan
 lease 0 12
show ip dhcp pool
show ip dhcp binding
debug ip dhcp server events

interface g0/1.10
 ip helper-address 192.168.20.10

ntp server 192.168.20.10
ntp master 3
show ntp status
show ntp associations
```

## 23.8 Listes de contrôle d'accès (ACL)

```text
ip access-list standard BLOCK-EXTERNAL
 deny 203.0.113.0 0.0.0.255
 permit any

ip access-list extended LAN-TO-WAN
 permit tcp 192.168.10.0 0.0.0.255 any eq 80
 permit tcp 192.168.10.0 0.0.0.255 any eq 443
 permit icmp 192.168.10.0 0.0.0.255 any
 deny ip any any log

interface g0/0
 ip access-group LAN-TO-WAN out
```

```text
show access-lists
show ip access-lists
show access-lists LAN-TO-WAN
show ip interface g0/0 | include access list
clear access-list counters LAN-TO-WAN
```

⚠️ Une ACL se termine toujours par un `deny ip any any` implicite : ajoutez un `permit` explicite pour ce qui doit passer, et gardez une session console avant d'appliquer une ACL sur l'interface SSH.

## 23.9 VPN GRE et IPsec

```text
interface Tunnel0
 ip address 10.9.0.1 255.255.255.252
 tunnel source g0/0
 tunnel destination 198.51.100.2
 tunnel mode gre ip
 ip mtu 1400
 ip tcp adjust-mss 1360

crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 2
crypto isakmp key CISCO123 address 198.51.100.2
crypto ipsec transform-set TS-AES esp-aes esp-sha-hmac
crypto map VPN-MAP 10 ipsec-isakmp
 set peer 198.51.100.2
 set transform-set TS-AES
 match address 101
interface g0/0
 crypto map VPN-MAP
```

```text
show interfaces tunnel 0
show crypto isakmp sa
show crypto ipsec sa
show crypto map
debug crypto isakmp
```

## 23.10 Haute disponibilité L2

```text
interface range g0/1 - 2
 channel-group 1 mode active
interface port-channel 1
 ip address 192.168.56.10 255.255.255.0

interface g0/0
 standby 1 ip 192.168.56.254
 standby 1 priority 150
 standby 1 preempt
 standby 1 track g0/1 20
```

```text
show etherchannel summary
show interfaces port-channel 1
show standby
show standby brief
show vrrp
```

## 23.11 IPv6

```text
ipv6 unicast-routing
interface g0/0
 ipv6 address 2001:DB8:1::1/64
 ipv6 address FE80::1 link-local
 ipv6 nd ra interval 30
 no ipv6 nd suppress-ra
ipv6 route 2001:DB8:2::/64 2001:DB8:1::2
```

```text
show ipv6 interface brief
show ipv6 interface g0/0
show ipv6 route
show ipv6 neighbors
show ipv6 protocols
ping ipv6 2001:DB8:1::2
traceroute ipv6 2001:DB8:2::1
```

## 23.12 QoS

```text
class-map match-any VOIX
 match dscp ef
policy-map QOS-OUT
 class VOIX
  priority percent 20
 class class-default
  fair-queue
interface g0/0
 service-policy output QOS-OUT
```

```text
show policy-map interface g0/0
show class-map
show ip dscp
```

## 23.13 Supervision et vérification

```text
snmp-server community public RO
logging 192.168.20.20
logging trap informational
no cdp enable                           ! sur une interface exposée

show logging
show processes cpu history
show memory statistics
show interfaces counters errors
show version
show inventory
show users
show clock
show archive config differences          ! si disponible
```

Raccourcis Packet Tracer : onglet **CLI** de l'équipement, **Simulation** pour observer les PDU, **Inspecteur PDU** pour voir l'en-tête trame/paquet, et `Check Results` dans les activités notées.

---

[← 22. Mesurer et diagnostiquer les performances](../04-avance/22-performance.md) · [Sommaire](../README.md) · [24. Exercices Packet Tracer →](24-exercices.md)
