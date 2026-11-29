[← 24. Exercices](24-exercices.md) · [Sommaire](../README.md) · [25. Pour aller plus loin →](25-aller-plus-loin.md)

---

# Corrigés des exercices Packet Tracer

Ces propositions ne sont pas les seules solutions valables. Les exercices 17 à 20 et 23 modifient la sécurité ou la redondance : sauvegardez le `.pkt` et gardez une session console ouverte.

## Niveau 1 — CLI et adressage

Chapitres utiles : [§1](../01-fondamentaux/01-introduction.md), [§2](../01-fondamentaux/02-adressage-ipv4.md).

1. ```text
   Router> enable
   Router# configure terminal
   Router(config)# interface g0/0
   Router(config-if)# ip address 192.168.1.1 255.255.255.0
   Router(config-if)# no shutdown
   Router(config-if)# end
   Router# show ip interface brief
   ```
   Sur la PC : IP `192.168.1.10`, masque `255.255.255.0`. `show ip interface brief` doit afficher `up/up` pour `GigabitEthernet0/0`.

2. Passer de `/24` à `/26` → 4 réseaux de 64 adresses :
   `192.168.20.0/26` (`.1-.62`, bcast `.63`) ; `.64/26` (`.65-.126`, `.127`) ; `.128/26` (`.129-.190`, `.191`) ; `.192/26` (`.193-.254`, `.255`).

3. `/26` = masque `255.255.255.192`. Réseau `10.42.7.128`, broadcast `10.42.7.191`, 62 hôtes utilisables. Commande : `ip address 10.42.7.130 255.255.255.192`.

4. ```text
   Router# show version
   Router# show running-config | section interface
   Router# copy running-config startup-config
   Router# reload
   ```
   Après rechargement, `show running-config` doit contenir l'adresse configurée. Sans `copy`, la configuration est perdue.

## Niveau 2 — Commutation, ARP et VLAN

Chapitres utiles : [§3](../01-fondamentaux/03-ethernet-vlan.md), [§6](../01-fondamentaux/06-captures.md).

5. ```text
   Switch(config)# vlan 10
   Switch(config-vlan)# name Utilisateurs
   Switch(config)# vlan 20
   Switch(config-vlan)# name Serveurs
   Switch(config)# interface f0/1
   Switch(config-if)# switchport mode access
   Switch(config-if)# switchport access vlan 10
   Switch(config)# interface f0/2
   Switch(config-if)# switchport mode access
   Switch(config-if)# switchport access vlan 20
   ```
   `show vlan brief` doit lister les ports dans les bons VLAN.

6. ```text
   Switch(config)# interface g0/1
   Switch(config-if)# switchport mode trunk
   Switch(config-if)# switchport trunk allowed vlan 10,20
   Switch(config-if)# switchport trunk native vlan 99
   ```
   Sans routeur (ou SVI), les VLAN sont des domaines de diffusion distincts : le ping échoue. Le trunk transporte les trames taguées des deux VLAN.

7. Sur la PC, invite de commandes : `arp -a` (équivalent de `show arp` sur l'équipement). Sur le switch : `show mac address-table dynamic`. En mode Simulation, l'inspecteur PDU montre la requête ARP en broadcast et la réponse en unicast.

8. ```text
   Switch(config-if)# spanning-tree portfast
   Switch(config-if)# spanning-tree bpduguard enable
   Switch(config-if)# switchport port-security
   Switch(config-if)# switchport port-security maximum 2
   Switch(config-if)# switchport port-security mac-address sticky
   Switch(config-if)# switchport port-security violation restrict
   ```
   `show port-security interface f0/1` indique le mode, le nombre maximal et le compteur de violations.

## Niveau 3 — Routage

Chapitres utiles : [§7](../02-routage-services/07-tables-de-routage.md), [§8](../02-routage-services/08-routage-dynamique.md), [§9](../02-routage-services/09-nat.md).

9. Sur R1 : `ip route 10.0.23.0 255.255.255.0 10.0.12.2`. Sur R3 : `ip route 10.0.12.0 255.255.255.0 10.0.23.2`. Sur R2 : une route vers chaque LAN. `show ip route static` affiche les routes avec `[1/0]` (AD 1, métrique 0).

10. ```text
    R1(config)# router ospf 1
    R1(config-router)# network 10.0.12.0 0.0.0.3 area 0
    R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
    R1(config-router)# router-id 1.1.1.1
    ```
    `show ip ospf neighbor` doit afficher `FULL/DR` ou `FULL/DROTHER`. Après changement du router-id : `clear ip ospf process`.

11. ```text
    Router(config)# interface g0/1
    Router(config-if)# ip nat inside
    Router(config)# interface g0/0
    Router(config-if)# ip nat outside
    Router(config)# ip access-list standard NAT-INSIDE
    Router(config-std-nacl)# permit 192.168.10.0 0.0.0.255
    Router(config)# ip nat inside source list NAT-INSIDE interface g0/0 overload
    Router(config)# ip nat inside source static tcp 192.168.20.10 80 interface g0/0 8080
    ```
    `show ip nat translations` montre la traduction PAT et la translation statique du port 8080.

12. ```text
    R1(config)# router eigrp 100
    R1(config-router)# network 10.0.12.0 0.0.0.3
    R1(config-router)# no auto-summary
    R1(config)# ip route 10.0.23.0 255.255.255.0 10.0.12.2 200
    ```
    La statique avec AD 200 reste invisible tant qu'EIGRP (AD 90) fournit la route. Si le lien EIGRP tombe, la route `200` réapparaît dans `show ip route static`.

## Niveau 4 — Services réseau

Chapitres utiles : [§10](../02-routage-services/10-dns.md), [§11](../02-routage-services/11-dhcp.md), [§12](../02-routage-services/12-ntp.md).

13. Sur le serveur PT : onglet **Services → DNS**, activer le service, ajouter `srv.siege.lan` → `192.168.20.10` (A), `www.siege.lan` → même IP, `web.siege.lan` → CNAME de `www`. Sur la PC : `ip name-server 192.168.20.10` (si demandé) puis `nslookup srv.siege.lan`. Sur le routeur : `show hosts`.

14. ```text
    Router(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.99
    Router(config)# ip dhcp pool VLAN10
    Router(dhcp-config)# network 192.168.10.0 255.255.255.0
    Router(dhcp-config)# default-router 192.168.10.1
    Router(dhcp-config)# dns-server 192.168.20.10
    Router(dhcp-config)# domain-name siege.lan
    Router(dhcp-config)# lease 0 12
    ```
    `show ip dhcp binding` affiche l'IP attribuée, l'MAC et l'expiration.

15. ```text
    Router(config)# interface g0/1.10
    Router(config-subif)# ip helper-address 192.168.20.10
    ```
    Sans helper, la diffusion DHCP ne traverse pas le routeur. En mode Simulation, on voit la requête relayed avec l'adresse du relais comme `giaddr`.

16. Serveur PT : **Services → NTP → On**. Routeur : `ntp server 192.168.20.10` (ou `ntp master 3` si le routeur sert de source). `show ntp status` doit indiquer `Clock is synchronized`, `stratum` supérieur à celui de la source.

## Niveau 5 — Sécurité

Chapitres utiles : [§13](../03-securite/13-nftables.md), [§14](../03-securite/14-vpn.md), [§15](../03-securite/15-attaques-reseau.md), [§16](../03-securite/16-tls-pki.md).

17. ⚠️ Gardez une console : l'ACL en sortie peut couper votre accès.
    ```text
    ip access-list extended LAN-TO-WAN
     permit tcp 192.168.10.0 0.0.0.255 any eq 80
     permit tcp 192.168.10.0 0.0.0.255 any eq 443
     permit icmp 192.168.10.0 0.0.0.255 any
     deny ip any any log
    interface g0/0
     ip access-group LAN-TO-WAN out
    ```
    `show access-lists` affiche les compteurs par ligne ; la ligne `deny` doit rester à 0 si seul du HTTP/ICMP est généré.

18. ```text
    Switch(config)# ip dhcp snooping
    Switch(config)# ip dhcp snooping vlan 10
    Switch(config)# interface g0/1
    Switch(config-if)# ip dhcp snooping trust
    Switch(config)# ip arp inspection vlan 10
    ```
    `show ip dhcp snooping` liste les VLAN et les ports fiables ; `show ip dhcp snooping binding` montre les baux appris. Un serveur rogue sur un port non fiable ne doit pas répondre.

19. ```text
    R1(config)# interface tunnel 0
    R1(config-if)# ip address 10.9.0.1 255.255.255.252
    R1(config-if)# tunnel source g0/0
    R1(config-if)# tunnel destination 198.51.100.2
    R1(config-if)# tunnel mode gre ip
    R1(config-if)# ip mtu 1400
    R1(config-if)# ip tcp adjust-mss 1360
    ```
    `show interfaces tunnel 0` doit afficher `up/up`. Sur R2, config symétrique avec `.2`. Le ping vers l'IP du tunnel valide l'encapsulation.

20. ```text
    Router(config)# hostname R1
    R1(config)# ip domain-name siege.lan
    R1(config)# crypto key generate rsa modulus 1024
    R1(config)# ip ssh version 2
    R1(config)# service password-encryption
    R1(config)# login block-for 60 attempts 3 within 30
    R1(config)# line vty 0 4
    R1(config-line)# login local
    R1(config-line)# transport input ssh
    R1(config)# username admin secret MotDePasseFort
    ```
    `show ip ssh` confirme la version 2. ⚠️ Créez l'utilisateur **avant** de passer `transport input ssh`, sinon vous perdez l'accès VTY.

## Niveau 6 — IPv6, disponibilité et diagnostic

Chapitres utiles : [§18](../04-avance/18-ipv6.md), [§19](../04-avance/19-qos.md), [§20](../04-avance/20-haute-disponibilite.md), [§22](../04-avance/22-performance.md).

21. ```text
    Router(config)# ipv6 unicast-routing
    Router(config)# interface g0/0
    Router(config-if)# ipv6 address 2001:DB8:1::1/64
    Router(config-if)# ipv6 address FE80::1 link-local
    Router(config-if)# no shutdown
    ```
    `show ipv6 interface brief` affiche l'adresse globale et la link-local ; `show ipv6 route` contient la route connectée `C 2001:DB8:1::/64`. Le `/64` est attendu pour SLAAC.

22. ```text
    Switch(config)# interface range g0/1 - 2
    Switch(config-if-range)# channel-group 1 mode active
    Switch(config)# interface port-channel 1
    Switch(config-if)# switchport mode trunk
    ```
    `show etherchannel summary` doit indiquer `(SU)` pour le port-channel et `P` pour les membres. Couper un membre ne doit pas interrompre le trafic.

23. ⚠️ Testez la bascule depuis une PC avec un ping continu, pas depuis la session du routeur actif.
    ```text
    R1(config)# interface g0/0
    R1(config-if)# standby 1 ip 192.168.56.254
    R1(config-if)# standby 1 priority 150
    R1(config-if)# standby 1 preempt
    R1(config-if)# standby 1 track g0/1 20
    ```
    Sur R2 : même groupe avec `priority 100`. `show standby brief` affiche R1 comme `Active`. Si son lien suivi tombe, la priorité passe à 130 et R2 prend le relais.

24. ```text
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
    `show policy-map interface g0/0` affiche les paquets correspondant à la classe VOIX. `show interfaces g0/0 counters errors` et `show ip traffic` complètent le diagnostic ; `show processes cpu history` vérifie que le routeur n'est pas la limite.

---

[← 24. Exercices](24-exercices.md) · [Sommaire](../README.md) · [25. Pour aller plus loin →](25-aller-plus-loin.md)
