[← 20. Haute disponibilité : EtherChannel, HSRP, VRRP](20-haute-disponibilite.md) · [Sommaire](../README.md) · [22. Mesurer et diagnostiquer les performances →](22-performance.md)

---

# 21. Tunnels et réseaux overlay

## 21.1 Tunnel, overlay et underlay

Un **tunnel** encapsule un paquet dans un autre paquet pour le transporter à travers un réseau intermédiaire. L'**underlay** est le réseau de transport (adresses publiques ou routées) ; l'**overlay** est le réseau logique porté par le tunnel. Cette séparation permet de relier des réseaux distants, mais ajoute de l'overhead et des contraintes MTU.

| Terme | Rôle | Exemple |
|---|---|---|
| Underlay | Transporte l'encapsulation | 198.51.100.0/30 entre routeurs |
| Overlay | Réseau logique porté | 10.10.0.0/30 dans le tunnel |
| Encapsulation | Ajoute des en-têtes | GRE ajoute IP + GRE |
| VTEP/Endpoint | Termine le tunnel | Routeur IOS, pare-feu, hôte |

⚠️ Un tunnel fonctionnel dépend d'abord de l'underlay : si les adresses de source/destination du tunnel ne se joignent pas, l'overlay ne montera jamais.

## 21.2 GRE sur Cisco IOS

GRE (Generic Routing Encapsulation) transporte différents protocoles dans IP. Configuration de base :

```cisco
R1(config)# interface Tunnel10
R1(config-if)# ip address 10.10.0.1 255.255.255.252
R1(config-if)# tunnel source GigabitEthernet0/0
R1(config-if)# tunnel destination 198.51.100.2
R1(config-if)# tunnel mode gre ip
R1(config-if)# no shutdown
```

Configuration symétrique sur R2 :

```cisco
R2(config)# interface Tunnel10
R2(config-if)# ip address 10.10.0.2 255.255.255.252
R2(config-if)# tunnel source GigabitEthernet0/0
R2(config-if)# tunnel destination 198.51.100.1
R2(config-if)# tunnel mode gre ip
R2(config-if)# no shutdown
```

Vérification :

```cisco
R1# show interfaces tunnel 10
R1# show ip interface brief
R1# show ip route
R1# ping 10.10.0.2
```

`show interfaces tunnel 10` doit afficher `Tunnel10 is up, line protocol is up` lorsque l'underlay est joignable et que la source/destination sont correctes.

## 21.3 Routage à travers le tunnel

Une fois le tunnel établi, on y route les réseaux distants comme sur une interface point à point.

```cisco
R1(config)# ip route 192.168.20.0 255.255.255.0 10.10.0.2
R2(config)# ip route 192.168.10.0 255.255.255.0 10.10.0.1
```

⚠️ Ne routez jamais la destination du tunnel à travers le tunnel lui-même. Cela provoque une récursion de routage et fait tomber l'interface Tunnel.

## 21.4 MTU, MSS et IPsec en couverture

GRE ajoute de l'overhead (typiquement 24 octets pour GRE IPv4). Avec IPsec, l'overhead augmente encore. Il faut souvent réduire le MTU du tunnel ou ajuster le MSS TCP.

```cisco
R1(config)# interface Tunnel10
R1(config-if)# ip mtu 1400
R1(config-if)# ip tcp adjust-mss 1360
```

| Paramètre | Rôle | Repère |
|---|---|---|
| `ip mtu` | MTU IP sur le tunnel | 1400 en GRE simple, plus bas avec IPsec |
| `ip tcp adjust-mss` | Ajuste MSS des segments TCP SYN | MTU - 40 octets environ |
| `bandwidth` | Valeur informative pour routage/QoS | Ne limite pas réellement le débit |

**IPsec en couverture** : GRE chiffre peu par défaut ; en production, on associe souvent GRE à IPsec (ou on utilise un tunnel IPsec/VTI) pour la confidentialité et l'intégrité. Dans Packet Tracer, le support IPsec est limité selon les équipements et versions.

⚠️ Un symptôme classique de MTU incorrect : le ping passe, mais les applications TCP (HTTP, SSH) se figent ou échouent sur de gros paquets.

## 21.5 VXLAN et CNI : concepts hors Packet Tracer

**VXLAN** encapsule des trames L2 dans UDP/4789 pour étendre des segments réseau au-dessus d'un underlay L3. Les endpoints sont appelés VTEP et les segments sont identifiés par un VNI. Dans les environnements conteneurs, les **CNI** (Container Network Interface) comme Calico, Flannel ou Cilium mettent en œuvre des overlays ou des réseaux routés pour Kubernetes.

⚠️ **Hors Packet Tracer** : VXLAN, EVPN, VTEP de datacenter et CNI Kubernetes ne sont pas des fonctionnalités pratiques à implémenter dans Packet Tracer. Il faut les traiter comme des concepts d'architecture et les valider sur des plateformes adaptées (IOS XE/NX-OS, EVE-NG, CML, labs conteneurs).

## 21.6 Lab Packet Tracer

**Topologie** : `LAN1 192.168.10.0/24 — R1 — underlay 198.51.100.0/30 — R2 — LAN2 192.168.20.0/24`. Tunnel GRE `10.10.0.0/30` entre R1 et R2.

**Configuration R1** :

```cisco
hostname R1
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/1
 ip address 198.51.100.1 255.255.255.252
 no shutdown
interface Tunnel10
 ip address 10.10.0.1 255.255.255.252
 tunnel source GigabitEthernet0/1
 tunnel destination 198.51.100.2
 tunnel mode gre ip
 ip mtu 1400
 ip tcp adjust-mss 1360
ip route 192.168.20.0 255.255.255.0 10.10.0.2
```

**Configuration R2** :

```cisco
hostname R2
interface GigabitEthernet0/0
 ip address 192.168.20.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/1
 ip address 198.51.100.2 255.255.255.252
 no shutdown
interface Tunnel10
 ip address 10.10.0.2 255.255.255.252
 tunnel source GigabitEthernet0/1
 tunnel destination 198.51.100.1
 tunnel mode gre ip
 ip mtu 1400
 ip tcp adjust-mss 1360
ip route 192.168.10.0 255.255.255.0 10.10.0.1
```

**Vérification** :

```cisco
R1# show ip interface brief
R1# show interfaces tunnel 10
R1# show ip route
R1# ping 10.10.0.2
R1# traceroute 192.168.20.10
```

**Résultats attendus** : `Tunnel10` est `up/up`, le ping vers `10.10.0.2` réussit, la route vers `192.168.20.0/24` pointe via `10.10.0.2`, et un ping de PC1 vers PC2 traverse le tunnel. Si le tunnel est `up/down`, vérifiez la joignabilité underlay avec `ping 198.51.100.2`.

---

[← 20. Haute disponibilité : EtherChannel, HSRP, VRRP](20-haute-disponibilite.md) · [Sommaire](../README.md) · [22. Mesurer et diagnostiquer les performances →](22-performance.md)
