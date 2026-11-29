[← 13. Sécurité par listes de contrôle d'accès (ACL)](13-nftables.md) · [Sommaire](../README.md) · [15. Attaques réseau et durcissement →](15-attaques-reseau.md)

---

# 14. VPN : GRE et IPsec site-à-site

## 14.1 Rôles et différences

**GRE** (`tunnel mode gre ip`, protocole IP 47) transporte n'importe quel protocole dans un tunnel mais ne chiffre **rien**. **IPsec** chiffre et authentifie les paquets avec ESP (protocole 50) ; IKE négocie les clés sur UDP/500 et bascule en UDP/4500 derrière NAT. Un tunnel GRE seul n'est donc pas un VPN sécurisé : il se réserve au laboratoire ou doit être protégé par IPsec. En site-à-site, les deux routeurs établissent les SA seulement lorsqu'un paquet correspond au trafic dit *intéressant*.

## 14.2 Interface Tunnel et GRE

```bash
R1(config)# interface Tunnel0
R1(config-if)# ip address 10.0.0.1 255.255.255.252
R1(config-if)# tunnel source GigabitEthernet0/1
R1(config-if)# tunnel destination 203.0.113.2
R1(config-if)# tunnel mode gre ip
R1# show interfaces tunnel 0
```

L'adresse du tunnel est logique (`10.0.0.1/30`) ; la source et la destination sont les adresses **WAN** des routeurs. `show interfaces tunnel 0` doit afficher `Tunnel0 is up, line protocol is up`. Ajoutez `keepalive 10 3` pour que le protocole tombe si le pair disparaît.

## 14.3 IKE : phase 1

La phase 1 authentifie les pairs et crée la SA IKE. On la définit avec `crypto isakmp policy 10`, puis `encr aes`, `hash sha`, `authentication pre-share`, `group 2` et `lifetime 86400` ; le secret partagé se déclare avec `crypto isakmp key CiscoVPN address 203.0.113.2`. La policy doit être **identique** des deux côtés. ⚠️ `group 2`, `hash sha` et une clé courte conviennent à Packet Tracer, pas à la production : visez `group 14`, `hash sha256` et une clé longue ou des certificats.

## 14.4 IPsec : phase 2 et crypto map

La phase 2 chiffre les données. Créez `ip access-list extended VPN_INTERESTING` avec `permit ip 192.168.10.0 0.0.0.255 192.168.20.0 0.0.0.255`, puis `crypto ipsec transform-set TS esp-aes esp-sha-hmac`. La `crypto map CMAP 10 ipsec-isakmp` lie le peer (`set peer`), le transform-set (`set transform-set TS`) et l'ACL (`match address VPN_INTERESTING`) ; appliquez-la enfin sur l'interface **sortante** vers le pair avec `crypto map CMAP`. L'ACL du pair doit être le miroir exact de la première.

## 14.5 Vérification des associations

| Commande | Ce qu'on lit |
|---|---|
| `show crypto isakmp sa` | `QM_IDLE` = phase 1 établie |
| `show crypto ipsec sa` | `pkts encaps`/`decaps` qui augmentent |
| `show interfaces tunnel 0` | Source, destination et état up/up |
| `show crypto map` | Peer, transform-set et ACL associés |

Les SA n'apparaissent qu'au premier paquet correspondant à l'ACL : un `ping` depuis PC1 déclenche la négociation. `clear crypto sa` force une nouvelle négociation.

## 14.6 Lab Packet Tracer

**Topologie** : R1 (2911) LAN `192.168.10.1/24` → SW1 (2960) → PC1 `192.168.10.10` ; R2 (2911) LAN `192.168.20.1/24` → SW2 (2960) → Server1 `192.168.20.10`. Les WAN sont reliés par `203.0.113.0/30`. Sur chaque 2960 : `vlan 10`, `interface range Fa0/1-3` puis `switchport access vlan 10`.

```text
PC1 ── SW1 ── R1 ── 203.0.113.0/30 ── R2 ── SW2 ── Server1
192.168.10.0/24                          192.168.20.0/24
```

Configuration complète de R1 (console ouverte) :

```bash
configure terminal
hostname R1
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/1
 ip address 203.0.113.1 255.255.255.252
 no shutdown
ip route 0.0.0.0 0.0.0.0 203.0.113.2
ip access-list extended VPN_INTERESTING
 permit ip 192.168.10.0 0.0.0.255 192.168.20.0 0.0.0.255
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 2
crypto isakmp key CiscoVPN address 203.0.113.2
crypto ipsec transform-set TS esp-aes esp-sha-hmac
crypto map CMAP 10 ipsec-isakmp
 set peer 203.0.113.2
 set transform-set TS
 match address VPN_INTERESTING
interface GigabitEthernet0/1
 crypto map CMAP
write memory
```

Configuration complète de R2 (symétrie) :

```bash
configure terminal
hostname R2
interface GigabitEthernet0/0
 ip address 192.168.20.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/1
 ip address 203.0.113.2 255.255.255.252
 no shutdown
ip route 0.0.0.0 0.0.0.0 203.0.113.1
ip access-list extended VPN_INTERESTING
 permit ip 192.168.20.0 0.0.0.255 192.168.10.0 0.0.0.255
crypto isakmp policy 10
 encr aes
 hash sha
 authentication pre-share
 group 2
crypto isakmp key CiscoVPN address 203.0.113.1
crypto ipsec transform-set TS esp-aes esp-sha-hmac
crypto map CMAP 10 ipsec-isakmp
 set peer 203.0.113.1
 set transform-set TS
 match address VPN_INTERESTING
interface GigabitEthernet0/1
 crypto map CMAP
write memory
```

Vérifications et résultats attendus après `ping 192.168.20.10` depuis PC1 :

```text
R1# show crypto isakmp sa
203.0.113.1  203.0.113.2  QM_IDLE  1001 ACTIVE
R1# show crypto ipsec sa
  pkts encaps: 5, #encrypt success: 5
  pkts decaps: 5, #decrypt success: 5
PC1> ping 192.168.20.10
Success rate is 100 percent (5/5)
```

## 14.7 Dépannage

| Symptôme | Cause probable | Commande |
|---|---|---|
| `MM_NO_STATE` persistant | Clé ou policy divergente | `show crypto isakmp sa`, `debug crypto isakmp` |
| `QM_IDLE` mais pas de trafic | ACL intéressante mal inversée | `show crypto map`, `show access-lists` |
| Tunnel GRE down/down | `tunnel source` ou `destination` erronée | `show interfaces tunnel 0` |

Appliquez la `crypto map` **en dernier** : dès qu'elle est active, le trafic en clair vers le pair cesse de circuler. Gardez la console ouverte pendant les tests.

---

[← 13. Sécurité par listes de contrôle d'accès (ACL)](13-nftables.md) · [Sommaire](../README.md) · [15. Attaques réseau et durcissement →](15-attaques-reseau.md)
