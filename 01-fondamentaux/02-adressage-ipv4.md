[← 1. Introduction et modèle TCP/IP](01-introduction.md) · [Sommaire](../README.md) · [3. Ethernet, ARP et VLAN →](03-ethernet-vlan.md)

---

# 2. Adressage IPv4, masques et CIDR

## 2.1 Adresse et masque en binaire

Une adresse IPv4 est un entier de 32 bits écrit en quatre octets. Le masque
sépare la partie **réseau** (bits à `1`) de la partie **hôte** (bits à `0`) ;
la notation CIDR `/n` compte ces bits réseau.

```text
192 . 168 . 10 . 65
11000000.10101000.00001010.01000001
255 . 255 . 255 . 192   = /26
11111111.11111111.11111111.11000000
```

Sur IOS, on saisit une adresse et un masque **décimal** (pas de `/24`) :
`ip address 192.168.10.65 255.255.255.192`.

## 2.2 Classes historiques et CIDR

| Classe | Premier octet | Plage | Masque par défaut |
|---|---|---|---|
| A | `0xxxxxxx` | 1.0.0.0 – 126.255.255.255 | 255.0.0.0 (/8) |
| B | `10xxxxxx` | 128.0.0.0 – 191.255.0.0 | 255.255.0.0 (/16) |
| C | `110xxxxx` | 192.0.0.0 – 223.255.255.0 | 255.255.255.0 (/24) |

Le CIDR (RFC 4632) a remplacé les classes : une adresse de classe C peut porter
un `/26`. Les classes D (multicast) et E (réservé) ne sont pas attribuables.

## 2.3 Réseau, broadcast et le /24

L'adresse **réseau** a tous les bits hôte à `0`, le **broadcast** à `1` ; les
autres sont attribuables. Calcul : ET bit-à-bit adresse ↔ masque.

```text
adresse    ...00001010.01|000001   (.65)
masque     ...11111111.11|000000   (/26)
réseau     ...00001010.01|000000   = 192.168.10.64
broadcast  ...00001010.01|111111   = 192.168.10.127
utilisables : .65 → .126           = 62 hôtes
```

Le `/24` fondamental : `192.168.1.0/24` = 256 adresses, **254 utilisables**
(`.1` à `.254`) ; `.0` est le réseau, `.255` le broadcast, `.1` la passerelle.

> ⚠️ Des masques différents sur le même segment font croire à tort que les
> machines sont voisines : les paquets partent alors vers la passerelle.

## 2.4 Tableau des masques

| CIDR | Masque | Adresses | Utilisables | Usage |
|---|---|---|---|---|
| /16 | 255.255.0.0 | 65 536 | 65 534 | Ancienne classe B |
| /24 | 255.255.255.0 | 256 | **254** | LAN standard |
| /26 | 255.255.255.192 | 64 | 62 | Petit LAN, DMZ |
| /27 | 255.255.255.224 | 32 | 30 | Serveurs |
| /30 | 255.255.255.252 | 4 | 2 | Liaison routeur ↔ routeur |

Un `/26` contient `2^(32-26) = 64` adresses ; le `/30` ne laisse que 2 hôtes.

## 2.5 VLSM et découpage

Le **VLSM** (*Variable Length Subnet Mask*) utilise plusieurs masques dans un
même bloc, en affectant les plus gros réseaux d'abord. Exemple pour 50, 50, 25
et 12 postes dans `192.168.10.0/24` :

```text
192.168.10.0/24
 ├─ /26  LAN-A   192.168.10.0/26      .1 à .62      62 hôtes
 ├─ /26  LAN-B   192.168.10.64/26     .65 à .126    62 hôtes
 ├─ /27  DMZ     192.168.10.128/27    .129 à .158   30 hôtes
 ├─ /28  Mgmt    192.168.10.160/28    .161 à .174   14 hôtes
 └─ libre        192.168.10.176/28    .177 à .190   14 hôtes
```

Alignement : `/26` sur un multiple de 64, `/27` sur 32, `/28` sur 16 ; pas de chevauchement.

## 2.6 RFC 1918 et adresses spéciales

| Plage | CIDR | Taille |
|---|---|---|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 | 16 777 216 |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 | 1 048 576 |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 | 65 536 |

Ces adresses privées ne sont pas routables sur Internet : il faut du NAT
(chapitre 9). À connaître : `127.0.0.0/8`, `169.254.0.0/16`, `0.0.0.0/0`.

## 2.7 Configurer une adresse sur IOS

```text
R1# configure terminal
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
R1# show ip interface gigabitEthernet 0/0
R1# write memory
```

`show ip interface` rappelle masque, MTU et compteurs. Une interface
`administratively down` reste muette tant que `no shutdown` n'est pas saisi.

## 2.8 Lab Packet Tracer

Deux routeurs **1941** reliés en `/30`, chacun avec un LAN.

```text
PC-A .10 ─ SW ─ GE0/0 R1 ── GE0/1 ── GE0/0 R2 ─ SW ─ Server .80
          192.168.10.0/24   10.0.0.0/30     192.168.20.0/24
                .1             .1  .2              .1
```

1. Câblez PC/serveur ↔ switchs ↔ routeurs, puis R1 ↔ R2.
2. Réglez les PC : `192.168.10.10/24` passerelle `.1`, et
   `192.168.20.80/24` passerelle `.1`.
3. Appliquez les adresses ci-dessus avec `ip address` + `no shutdown`.
4. Ajoutez les routes statiques :

```text
R1(config)# ip route 192.168.20.0 255.255.255.0 10.0.0.2
R2(config)# ip route 192.168.10.0 255.255.255.0 10.0.0.1
```

5. Testez `ping 192.168.20.80` depuis PC-A, puis vérifiez :

```text
R1# show ip interface brief
R1# show ip route
```

```text
GigabitEthernet0/0     192.168.10.1    YES manual up   up
GigabitEthernet0/1     10.0.0.1        YES manual up   up
S    192.168.20.0/24 [1/0] via 10.0.0.2
PC> ping 192.168.20.80  → 4 réponses sur 4, TTL 62
```

> ⚠️ Sans route statique (`S` dans `show ip route`), R1 répond
> `Destination host unreachable` au PC-A.

---

[← 1. Introduction et modèle TCP/IP](01-introduction.md) · [Sommaire](../README.md) · [3. Ethernet, ARP et VLAN →](03-ethernet-vlan.md)
