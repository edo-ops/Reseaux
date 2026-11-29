[Sommaire](../README.md) · [2. Adressage IPv4, masques et CIDR →](02-adressage-ipv4.md)

---

# 1. Introduction et modèle TCP/IP

## 1.1 OSI et TCP/IP : deux lectures du même réseau

Un paquet ne voyage jamais seul : il est encapsulé à chaque étage. Le modèle
OSI (ISO 7498) décrit 7 couches, TCP/IP (RFC 1122) en décrit 4. Cisco emploie
le vocabulaire OSI dans ses schémas et ses commandes `show`.

| Couche OSI | TCP/IP | PDU | Protocoles | Commande IOS |
|---|---|---|---|---|
| 7. Application | Application | Données | HTTP, DNS, DHCP | `show ip traffic` |
| 4. Transport | Transport | Segment | TCP, UDP | `show ip traffic` |
| 3. Réseau | Internet | Paquet | IP, ICMP | `show ip interface` |
| 2. Liaison | Accès réseau | Trame | Ethernet, 802.1Q | `show mac address-table` |
| 1. Physique | Accès réseau | Bits | RJ45, SFP | `show interfaces` |

> ⚠️ Diagnostiquez de bas en haut : `show interfaces` (couche 1),
> `show mac address-table` (couche 2), `show ip interface brief` (couche 3).

## 1.2 Encapsulation et PDU

À l'émission, chaque couche ajoute un en-tête ; à la réception, elle le retire.
L'unité change de nom : **données → segment → paquet → trame → bits**.

```text
 Application   [ données : GET /index.html ]
      │  + TCP (ports 49152 → 80, SEQ, ACK)
      ▼
 Transport     [ TCP | données ]
      │  + IP (192.168.10.10 → 209.165.200.225, TTL 64)
      ▼
 Réseau        [ IP | TCP | données ]
      │  + Ethernet (MAC dest, MAC src, EtherType 0x0800)
      ▼
 Liaison       [ Ethernet | IP | TCP | données | FCS ]
      │  + signal électrique
      ▼
 Physique      01001101... (bits)
```

Le champ `EtherType` (`0x0800` IPv4, `0x8100` 802.1Q) et le champ IP
`Protocol` (`6` TCP, `17` UDP, `1` ICMP) indiquent la couche suivante.

## 1.3 Ports, sockets et services

Une connexion TCP est identifiée par `(IP source, port source, IP destination,
port destination)`. Les ports sont sur 16 bits :

| Plage | Nom | Services courants |
|---|---|---|
| 0 à 1023 | Connus | 22 SSH/Telnet, 53 DNS, 80 HTTP, 443 HTTPS |
| 1024 à 49151 | Enregistrés | 161 SNMP, 3306 MySQL |
| 49152 à 65535 | Éphémères | attribués par l'hôte client |

Sur un routeur IOS, `show tcp brief` affiche les sessions TCP actives et
`show ip traffic` comptabilise les protocoles IP, ICMP, TCP et UDP.

## 1.4 RFC, IANA et adresses

Les **RFC** définissent les protocoles : RFC 791 (IP), 793 (TCP), 768 (UDP),
792 (ICMP). L'**IANA** gère ports et protocoles ; les **RIR** (RIPE NCC en
Europe) distribuent les blocs publics. Les blocs privés RFC 1918 servent au lab :
`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.

> Un port « connu » n'oblige personne : le changer n'est pas une sécurité.

## 1.5 Premiers pas sur un routeur IOS

```text
Router> enable
Router# show version
Router# show ip interface brief
Router# configure terminal
Router(config)# hostname R1
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
R1# write memory
```

| Commande | Niveau | Information |
|---|---|---|
| `show version` | EXEC | version IOS, uptime, modules |
| `show ip interface brief` | EXEC | état UP/DOWN et adresses |
| `show running-config \| section interface` | EXEC | configuration des interfaces |
| `show ip route` | EXEC | table de routage |

> ⚠️ `write memory` (ou `copy running-config startup-config`) sauvegarde :
> sans elle, tout est perdu au rechargement.

## 1.6 Lab Packet Tracer

Routeur **1941**, switch **2960**, un **PC** et un **Server**, en cuivre droit.

```text
 PC-A 192.168.10.10/24 ── Fa0/1 ─┐
                                 ├── SW-2960 ── Fa0/24 ── GE0/0 ── R1
 Server 192.168.10.80/24 ─ Fa0/2 ┘             192.168.10.1/24
```

1. Câblez en *Copper Straight-Through* (les ports passent au vert).
2. Sur le PC : *Desktop → IP Configuration* → `192.168.10.10`, masque
   `255.255.255.0`, passerelle `192.168.10.1`.
3. Sur le serveur : `192.168.10.80`, même masque et même passerelle.
4. Sur R1, saisissez la configuration du paragraphe 1.5, puis `write memory`.
5. Depuis le PC : `ping 192.168.10.1`.

```text
R1# show ip interface brief
R1# show interfaces gigabitEthernet 0/0
R1# show ip traffic
```

```text
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0     192.168.10.1    YES manual up                    up

PC> ping 192.168.10.1
Reply from 192.168.10.1: bytes=32 time<1ms TTL=64    (4 réponses sur 4)
```

> ⚠️ Si le lien reste orange, vérifiez le câble et `show interfaces status`.

## 1.7 Méthode de travail

1. Dessiner la topologie et noter les adresses attendues.
2. Couche 1 : LEDs, `show interfaces status`.
3. Couche 2 : `show mac address-table`.
4. Couche 3 : `show ip interface brief`, `show ip route`.
5. Tester avec `ping`, analyser avec `show ip traffic` ou `show tcp brief`.
6. Sauvegarder avec `write memory` et documenter la correction.

---

[Sommaire](../README.md) · [2. Adressage IPv4, masques et CIDR →](02-adressage-ipv4.md)
