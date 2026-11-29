[← 23. Aide-mémoire Cisco IOS et Packet Tracer](23-aide-memoire.md) · [Sommaire](../README.md) · [25. Pour aller plus loin →](25-aller-plus-loin.md) · [Corrigés](corriges-exercices.md)

---

# 24. Exercices Packet Tracer

24 exercices gradués à réaliser dans **Cisco Packet Tracer 8.x**. Essayez sans lire les corrigés, puis comparez avec [`corriges-exercices.md`](corriges-exercices.md). Sauvegardez votre fichier `.pkt` avant chaque série et utilisez `copy running-config startup-config` une fois validé.

**Matériel nécessaire** : routeurs 1941 ou 2911, switches 2960, PC, serveur générique Packet Tracer, câbles straight-through/crossover, module HWIC-2T si besoin.

## Niveau 1 — CLI et adressage

Chapitres utiles : [§1](../01-fondamentaux/01-introduction.md), [§2](../01-fondamentaux/02-adressage-ipv4.md).

1. Dans Packet Tracer, placez un routeur 2911, un switch 2960 et une PC. Reliez-les. Configurez `g0/0` du routeur en `192.168.1.1/24` et la PC en `192.168.1.10/24`. Vérifiez avec `show ip interface brief` et un ping.

2. Découpez `192.168.20.0/24` en 4 sous-réseaux égaux. Donnez réseau, masque, plage et broadcast de chacun, puis configurez le premier sur `g0/1` d'un routeur.

3. Une interface reçoit `10.42.7.130/26`. Calculez réseau et broadcast. Configurez l'interface avec le masque décimal correspondant et vérifiez avec `show ip interface`.

4. Explorez le CLI : `?`, `show version`, `show running-config | section interface`, `show ip interface brief`. Sauvegardez avec `copy running-config startup-config`, reloadez et vérifiez que la config persiste.

## Niveau 2 — Commutation, ARP et VLAN

Chapitres utiles : [§3](../01-fondamentaux/03-ethernet-vlan.md), [§6](../01-fondamentaux/06-captures.md).

5. Sur un switch 2960, créez les VLAN 10 `Utilisateurs` et 20 `Serveurs`. Placez `f0/1` dans le VLAN 10, `f0/2` dans le VLAN 20. Vérifiez avec `show vlan brief` et `show interfaces f0/1 switchport`.

6. Reliez deux switches par `g0/1` en trunk, autorisez les VLAN 10 et 20, laissez le VLAN 99 en native. Vérifiez avec `show interfaces trunk`. Expliquez pourquoi une PC sur le VLAN 10 ne ping pas une PC sur le VLAN 20 sans routeur.

7. Faites un ping entre deux PC du même VLAN, puis `arp -a` sur la PC (invite de commandes) et `show mac address-table` sur le switch. Observez l'apprentissage des adresses MAC. Utilisez le mode Simulation pour voir la trame ARP.

8. Activez `spanning-tree portfast` et `bpduguard enable` sur `f0/1`, puis `switchport port-security maximum 2` et `mac-address sticky`. Vérifiez avec `show spanning-tree interface f0/1` et `show port-security interface f0/1`.

## Niveau 3 — Routage

Chapitres utiles : [§7](../02-routage-services/07-tables-de-routage.md), [§8](../02-routage-services/08-routage-dynamique.md), [§9](../02-routage-services/09-nat.md).

9. Trois routeurs en chaîne R1-R2-R3. Configurez les liens en `/30` et les LAN. Ajoutez les routes statiques nécessaires pour que les deux LAN communiquent. Vérifiez avec `show ip route static` et `traceroute`.

10. Remplacez les routes statiques par OSPF (process 1, area 0). Vérifiez `show ip ospf neighbor`, `show ip route ospf` et `show ip protocols`. Changez le `router-id` et relancez le processus.

11. Sur un routeur frontière (WAN `g0/0`, LAN `g0/1`), configurez NAT overload pour le LAN `192.168.10.0/24` et publiez un serveur web interne en `8080`. Vérifiez avec `show ip nat translations` et un HTTP depuis une PC externe.

12. Déployez EIGRP AS 100 sur deux routeurs, puis ajoutez une route statique de secours avec une métrique plus élevée. Coupez un lien et observez la convergence avec `show ip route` et `debug eigrp fsm`.

## Niveau 4 — Services réseau

Chapitres utiles : [§10](../02-routage-services/10-dns.md), [§11](../02-routage-services/11-dhcp.md), [§12](../02-routage-services/12-ntp.md).

13. Sur un serveur Packet Tracer, activez le service DNS et créez les enregistrements A `srv.siege.lan`, `www.siege.lan` et le CNAME `web`. Configurez `ip name-server` sur la PC/R1 et testez avec `nslookup` et `show hosts`.

14. Configurez un pool DHCP IOS `VLAN10` (`192.168.10.0/24`, passerelle `.1`, DNS `.10`, bail 12 h), avec deux adresses exclues. Vérifiez `show ip dhcp pool` et `show ip dhcp binding` après demande d'adresse par la PC.

15. Le serveur DHCP est dans un autre VLAN : configurez `ip helper-address 192.168.20.10` sur l'interface du VLAN 10. Observez le DORA en mode Simulation et vérifiez le bail sur le serveur PT.

16. Activez le service NTP sur un serveur PT, configurez `ntp server` et `ntp master 3` sur le routeur. Vérifiez `show ntp status` et `show ntp associations`, puis expliquez le stratum observé.

## Niveau 5 — Sécurité

Chapitres utiles : [§13](../03-securite/13-nftables.md), [§14](../03-securite/14-vpn.md), [§15](../03-securite/15-attaques-reseau.md), [§16](../03-securite/16-tls-pki.md).

17. Écrivez une ACL étendue `LAN-TO-WAN` : HTTP/HTTPS autorisés, ICMP autorisé, tout le reste refusé avec `log`. Appliquez-la en sortie de `g0/0`. Vérifiez `show access-lists` et `show ip interface g0/0`, puis testez un ping et un HTTP.

18. Sur le switch, activez DHCP snooping avec `ip dhcp snooping vlan 10`, port trunk en `trust`, puis DAI. Vérifiez `show ip dhcp snooping` et `show ip dhcp snooping binding`. Simulez un serveur DHCP rogue sur un port non fiable.

19. Créez un tunnel GRE entre deux routeurs (`Tunnel0`, `10.9.0.1/30` et `.2`), `tunnel source`/`destination`, `ip mtu 1400`, `ip tcp adjust-mss 1360`. Vérifiez `show interfaces tunnel 0` et un ping sur l'IP du tunnel.

20. Configurez `crypto key generate rsa`, `ip ssh version 2`, `service password-encryption` et `login block-for 60 attempts 3 within 30`. Vérifiez `show ip ssh` et `show running-config | section line vty`.

## Niveau 6 — IPv6, disponibilité et diagnostic

Chapitres utiles : [§18](../04-avance/18-ipv6.md), [§19](../04-avance/19-qos.md), [§20](../04-avance/20-haute-disponibilite.md), [§22](../04-avance/22-performance.md).

21. Activez `ipv6 unicast-routing`, configurez `2001:DB8:1::1/64` sur `g0/0` et une link-local. Vérifiez `show ipv6 interface brief`, `show ipv6 route` et un `ping ipv6`.

22. Configurez un EtherChannel LACP entre deux switches (`channel-group 1 mode active`) et vérifiez `show etherchannel summary`. Coupez un lien membre et constatez la continuité.

23. Sur deux routeurs, configurez HSRP : VIP `.254`, priorité 150 sur R1, `preempt`, `track` sur l'interface WAN. Vérifiez `show standby brief` et simulez la panne du routeur actif.

24. Créez une `class-map` DSCP EF et une `policy-map` avec `priority percent 20`, appliquées en sortie de `g0/0`. Vérifiez `show policy-map interface g0/0`, puis diagnostiquez une panne avec `show interfaces counters errors`, `show ip traffic` et `show processes cpu history`.

---

[Corrigés →](corriges-exercices.md)

---

[← 23. Aide-mémoire Cisco IOS et Packet Tracer](23-aide-memoire.md) · [Sommaire](../README.md) · [25. Pour aller plus loin →](25-aller-plus-loin.md) · [Corrigés](corriges-exercices.md)
