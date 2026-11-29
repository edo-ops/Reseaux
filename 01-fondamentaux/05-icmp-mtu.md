[← 4. TCP et UDP](04-tcp-udp.md) · [Sommaire](../README.md) · [6. Capturer et analyser le trafic →](06-captures.md)

---

# 5. ICMP, ping, traceroute et MTU

## 5.1 ICMP : signalisation d'IP

ICMP (RFC 792), encapsulé dans IP (`Protocol = 1`), transporte contrôle et erreurs.

| Type | Code | Signification |
|---|---|---|
| 0 / 8 | 0 | Echo Reply / Echo Request (ping) |
| 3 | 0 / 1 / 3 | Network / Host / Port Unreachable |
| 3 | 4 | Frag Needed and DF set (PMTUD) |
| 11 | 0 | Time Exceeded (TTL expiré) |

```text
R1# show ip traffic
```

La section `ICMP statistics` compte messages, erreurs et redirections.

## 5.2 ping et ping étendu

`ping` envoie 5 échos de 100 octets. Le **ping étendu** fixe taille et bit DF :

```text
R1# ping
Target IP address: 10.0.0.2
Datagram size [100]: 1372
Extended commands [n]: y
Set DF bit in IP header? [no]: yes
```

Codes : `!` succès, `.` timeout, `U` unreachable, `M` *cannot fragment*.

```text
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 1/2/4 ms
```

> ⚠️ Un `M` signale qu'un routeur n'a pas pu fragmenter un paquet DF : c'est
> le symptôme direct d'un problème de MTU.

## 5.3 TTL et traceroute

Le TTL est décrémenté par routeur ; à zéro, un ICMP *Time Exceeded* (type 11) est renvoyé.

```text
R1 ──► R2 (TTL=1) ──► R3 (TTL=2) ──► cible
  ◄── Time Exceeded ─┘
```

```text
R1# traceroute 192.168.20.80
```

```text
  1 10.0.0.2 0 msec 0 msec 4 msec
  2 192.168.20.80 4 msec 4 msec 4 msec
```

Un `*` = routeur muet aux ICMP ; le TTL initial vaut 64 sous IOS.

## 5.4 MTU et fragmentation

Le **MTU** est la taille maximale de la charge de couche 2 : **1500 octets** sur
Ethernet. Au-delà, fragmentation (bit *More Fragments*) ; un fragment perdu force la retransmission totale.

```text
R1# show ip interface gigabitEthernet 0/0
```

```text
Internet address is 192.168.10.1/24
MTU is 1500 bytes
```

## 5.5 PMTUD, DF et réglages IOS

Le **PMTUD** (RFC 1191) cherche le MTU minimum du chemin : l'émetteur pose le bit
DF, un routeur trop étroit renvoie ICMP 3/4, l'émetteur réduit sa taille.

```text
R1(config)# interface gigabitEthernet 0/1
R1(config-if)# ip mtu 1400
R1(config-if)# ip tcp adjust-mss 1360
R1# show ip interface gigabitEthernet 0/1
```

`ip mtu 1400` limite les paquets IP sortants ; `ip tcp adjust-mss 1360` réécrit
l'option MSS des SYN (`1400 - 20 IP - 20 TCP = 1360`).

| Ping avec DF | Résultat | Interprétation |
|---|---|---|
| taille 1372 | `!!!!!` | 1372 + 20 = 1392 ≤ 1400 |
| taille 1373 | `MMMMM` | 1393 > 1400 : DF bloque la fragmentation |

> ⚠️ ICMP 3/4 filtré = TCP « gèle » (*PMTUD black hole*). En IPv6, les routeurs
> ne fragmentent jamais (MTU minimal 1280).

## 5.6 debug ip icmp et journaux

```text
R1# debug ip icmp
R1# ping 10.0.0.2
R1# show logging
R1# undebug all
```

```text
ICMP: echo reply rcvd, src 10.0.0.2, dst 10.0.0.1
ICMP: dst (10.0.0.2) frag. needed and DF set sent to 10.0.0.1
```

> ⚠️ `debug` consomme CPU : `undebug all` rapidement ; `clear logging` vide le buffer.

## 5.7 Lab Packet Tracer

Deux routeurs **1941** en `10.0.0.0/30`, un PC sur chaque LAN.

```text
PC-A ─ SW ─ GE0/0 R1 ─ GE0/1 ─ GE0/1 R2 ─ GE0/0 ─ SW ─ PC-B
192.168.10.10   10.0.0.1 .2 10.0.0.2      192.168.20.10
```

1. Configurez interfaces, `no shutdown`, routes statiques et passerelles ; vérifiez `ping 192.168.20.10` depuis R1 : `!!!!!`.
2. Appliquez `ip mtu 1400` et `ip tcp adjust-mss 1360` sur GE0/1 de R1.
3. Ping étendu avec DF : taille 1372 puis 1373.
4. `debug ip icmp`, ping 1373, `show logging`, `undebug all`.

```text
R1# show ip interface gigabitEthernet 0/1
R1# write memory
```

```text
MTU is 1400 bytes
TCP MSS adjust value is 1360
1372 avec DF → !!!!!    1373 avec DF → MMMMM
```

> ⚠️ Packet Tracer peut afficher `.` au lieu de `M` : `show logging` et `show ip traffic` prouvent le message.

---

[← 4. TCP et UDP](04-tcp-udp.md) · [Sommaire](../README.md) · [6. Capturer et analyser le trafic →](06-captures.md)
