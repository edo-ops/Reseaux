# Cours Réseau avancé — Cisco IOS & Packet Tracer

Un cours progressif et **avancé** sur les réseaux, centré sur **Cisco IOS** et les labs **Cisco Packet Tracer** : du modèle TCP/IP au routage OSPF/BGP, aux services DNS/DHCP/NTP, à la sécurité (ACL, VPN IPsec, port-security), à IPv6, à la QoS et à la haute disponibilité.

## Prérequis

- **Cisco Packet Tracer 8.x** (version gratuite via Cisco Networking Academy) installé sur le poste des apprenants.
- Notions de base en réseau (adresse IP, masque, passerelle). Aucun Linux n'est nécessaire pour suivre le cours.
- Chaque chapitre contient un lab Packet Tracer reproductible avec une topologie décrite et les commandes IOS correspondantes.

> ⚠️ Les labs modifient la configuration des équipements. Dans Packet Tracer, sauvegardez votre `.pkt` avant chaque manipulation et utilisez `copy running-config startup-config` une fois la configuration validée.

## Organisation

| Partie | Contenu |
|---|---|
| [Partie 1 — Fondamentaux](01-fondamentaux/01-introduction.md) | Modèle TCP/IP, adressage, Ethernet/VLAN, TCP/UDP, ICMP/MTU, inspection PDU |
| [Partie 2 — Routage et services](02-routage-services/07-tables-de-routage.md) | Routes statiques, OSPF/BGP/EIGRP, NAT, DNS, DHCP, NTP |
| [Partie 3 — Sécurité](03-securite/13-nftables.md) | ACL, VPN GRE/IPsec, durcissement, PKI, supervision |
| [Partie 4 — Réseau avancé](04-avance/18-ipv6.md) | IPv6, QoS, EtherChannel/HSRP, tunnels, performances |
| [Partie 5 — Référence et pratique](05-reference-pratique/23-aide-memoire.md) | Aide-mémoire IOS, exercices corrigés, ressources |
| [Partie 6 — Projet final](06-projet-final/26-tp-final.md) | TP Packet Tracer : réseau d'entreprise multi-sites |

## Partie 1 — Fondamentaux

| N° | Chapitre | Contenu |
|---|---|---|
| 01 | [Introduction et modèle TCP/IP](01-fondamentaux/01-introduction.md) | Couches, encapsulation, CLI IOS, Packet Tracer |
| 02 | [Adressage IPv4, masques et CIDR](01-fondamentaux/02-adressage-ipv4.md) | CIDR, VLSM, `ip address`, `show ip interface brief` |
| 03 | [Ethernet, ARP et VLAN](01-fondamentaux/03-ethernet-vlan.md) | MAC, ARP, 802.1Q, trunk, STP, port-security |
| 04 | [TCP et UDP](01-fondamentaux/04-tcp-udp.md) | Handshake, sessions, ports, `show ip traffic` |
| 05 | [ICMP, ping, traceroute et MTU](01-fondamentaux/05-icmp-mtu.md) | ICMP, TTL, `ip mtu`, `ip tcp adjust-mss` |
| 06 | [Capturer et analyser le trafic](01-fondamentaux/06-captures.md) | Mode Simulation, inspecteur PDU, `debug` |

## Partie 2 — Routage et services

| N° | Chapitre | Contenu |
|---|---|---|
| 07 | [Tables de routage et routage statique](02-routage-services/07-tables-de-routage.md) | `show ip route`, `ip route`, métriques |
| 08 | [Routage dynamique : RIP, OSPF, BGP](02-routage-services/08-routage-dynamique.md) | `router ospf`, `show ip ospf neighbor`, convergence |
| 09 | [NAT et translation d'adresses](02-routage-services/09-nat.md) | `ip nat inside/outside`, overload, `show ip nat translations` |
| 10 | [DNS : résolution et serveur Packet Tracer](02-routage-services/10-dns.md) | Serveur PT DNS, `ip name-server`, `show hosts` |
| 11 | [DHCP : attribution et relais](02-routage-services/11-dhcp.md) | `ip dhcp pool`, `ip helper-address`, `show ip dhcp binding` |
| 12 | [NTP et synchronisation du temps](02-routage-services/12-ntp.md) | `ntp server`, `ntp master`, `show ntp status` |

## Partie 3 — Sécurité

| N° | Chapitre | Contenu |
|---|---|---|
| 13 | [Sécurité par listes de contrôle d'accès (ACL)](03-securite/13-nftables.md) | ACL standard/étendue, `access-group`, anti-spoofing |
| 14 | [VPN : GRE et IPsec site-à-site](03-securite/14-vpn.md) | Tunnel GRE, `crypto map`, `show crypto ipsec sa` |
| 15 | [Attaques réseau et durcissement](03-securite/15-attaques-reseau.md) | Port-security, DHCP snooping, DAI, SSH v2 |
| 16 | [TLS, PKI et certificats](03-securite/16-tls-pki.md) | RSA, `ip http secure-server`, HTTPS/FTPS sur serveur PT |
| 17 | [Supervision et détection réseau](03-securite/17-supervision-reseau.md) | SNMP, syslog, `show processes cpu`, mode Simulation |

## Partie 4 — Réseau avancé

| N° | Chapitre | Contenu |
|---|---|---|
| 18 | [IPv6 : adressage, SLAAC, DHCPv6](04-avance/18-ipv6.md) | `ipv6 unicast-routing`, RA, `show ipv6 route` |
| 19 | [QoS et contrôle de congestion](04-avance/19-qos.md) | `class-map`, `policy-map`, `service-policy` |
| 20 | [Haute disponibilité : EtherChannel, HSRP, VRRP](04-avance/20-haute-disponibilite.md) | LACP, `standby`, `show etherchannel summary` |
| 21 | [Tunnels et réseaux overlay](04-avance/21-tunnels-overlay.md) | GRE, MTU/MSS, limites de Packet Tracer |
| 22 | [Mesurer et diagnostiquer les performances](04-avance/22-performance.md) | `show interfaces counters`, `show ip traffic`, baselines |

## Partie 5 — Référence et pratique

| N° | Chapitre | Contenu |
|---|---|---|
| 23 | [Aide-mémoire Cisco IOS et Packet Tracer](05-reference-pratique/23-aide-memoire.md) | Commandes `show`, modèles de configuration |
| 24 | [Exercices Packet Tracer](05-reference-pratique/24-exercices.md) | 24 exercices gradués |
| 25 | [Pour aller plus loin](05-reference-pratique/25-aller-plus-loin.md) | Ressources Cisco et parcours |

Les 24 exercices ont leurs pistes et [corrigés](05-reference-pratique/corriges-exercices.md).

## Partie 6 — Projet final

| N° | Chapitre | Contenu |
|---|---|---|
| 26 | [TP final — Réseau d'entreprise multi-sites (Packet Tracer)](06-projet-final/26-tp-final.md) | VLAN, OSPF, NAT, ACL, DHCP/DNS, GRE/IPsec |

Le TP fournit aussi une [checklist de vérification IOS](06-projet-final/verifier-tp.md) avec les commandes `show` et les résultats attendus, ainsi que les [corrigés des trois scénarios de panne](06-projet-final/corriges-pannes.md).

## Licence

Ce cours est distribué sous [licence MIT](LICENSE). Vous pouvez l'utiliser, le modifier et le redistribuer, y compris à des fins commerciales, à condition de conserver le texte de la licence et la mention de copyright. Aucune garantie n'est fournie.
