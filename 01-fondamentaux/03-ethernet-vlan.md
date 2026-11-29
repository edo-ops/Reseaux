[← 2. Adressage IPv4, masques et CIDR](02-adressage-ipv4.md) · [Sommaire](../README.md) · [4. TCP et UDP →](04-tcp-udp.md)

---

# 3. Ethernet, ARP et VLAN

## 3.1 Trames Ethernet et adresses MAC

Une MAC fait 48 bits ; la trame porte MAC destination, MAC source, `EtherType`
IPv4 (`0x0800`) ou VLAN (`0x8100`), données et FCS.

```text
[ Préambule | MAC dst | MAC src | EtherType | Données 46-1500 octets | FCS ]
ff:ff:ff:ff:ff:ff = broadcast de couche 2
```

```text
SW# show mac address-table
SW# show interfaces status
```

La table est apprise à partir des MAC **source** ; `clear mac address-table
dynamic` vide les entrées apprises.

## 3.2 Hub, switch et table de commutation

Hub (couche 1) = répétition et collisions ; switch 2960 (couche 2) =
apprentissage des MAC par port ; routeur 1941 (couche 3) = liaison entre réseaux
IP. Si la MAC est inconnue, le switch **inonde** la trame sur tout le VLAN.
⚠️ Un broadcast n'est arrêté que par un VLAN (3.4).

## 3.3 ARP et cache IOS

ARP résout une IPv4 du sous-réseau en MAC. Le résultat est stocké dans le cache :

```text
R1# show arp
R1# clear arp-cache
```

```text
Internet  192.168.10.1    -  000C.2921.AB01  ARPA  GigabitEthernet0/0
Internet  192.168.10.10   2  0060.5C1D.44E2  ARPA  GigabitEthernet0/0
```

> ARP ne franchit pas un routeur : on résout la MAC de la **passerelle**
> (`show ip route`), puis le routeur suivant refait sa résolution. Sans
> authentification, ARP est vulnérable à l'empoisonnement (chapitre 15).

## 3.4 VLAN, trunk 802.1Q et STP

Un port **access** appartient à un VLAN, un **trunk** transporte plusieurs VLAN
étiquetés IEEE 802.1Q (ID 1 à 4094). Le **STP** (802.1D, RSTP 802.1w) bloque
les liens redondants pour éviter les tempêtes de broadcast.

```text
SW(config)# vlan 10
SW(config-vlan)# name PC-USER
SW(config-vlan)# vlan 20
SW(config-vlan)# name SERVEURS
SW(config-vlan)# exit
SW(config)# interface fastEthernet 0/1
SW(config-if)# switchport mode access
SW(config-if)# switchport access vlan 10
SW(config-if)# interface fastEthernet 0/24
SW(config-if)# switchport mode trunk
SW(config-if)# switchport trunk allowed vlan 10,20
SW(config-if)# switchport trunk native vlan 99
SW(config-if)# spanning-tree portfast
SW(config-if)# end
SW# write memory
```

| Commande | Vérification |
|---|---|
| `show vlan brief` | VLAN et ports membres |
| `show interfaces trunk` | VLAN autorisés, native VLAN |
| `show spanning-tree` | racine, ports bloqués/forwarding |
| `show running-config \| section interface` | configuration des ports |

> ⚠️ Le **native VLAN** doit être identique aux deux bouts du trunk ; sinon
> fuites entre VLAN et message `%SPANTREE-2-RECV_PVID_ERR`. `portfast` uniquement
> sur port utilisateur, jamais vers un switch.

## 3.5 Port-security (aperçu)

```text
SW(config-if)# switchport port-security
SW(config-if)# switchport port-security maximum 1
SW(config-if)# switchport port-security violation shutdown
SW# show port-security interface fastEthernet 0/1
```

> ⚠️ Violation = port `err-disabled` ; `shutdown` puis `no shutdown`, ou
> `errdisable recovery cause psecure-violation`.

## 3.6 Lab Packet Tracer

Switch **2960**, routeur **1941**, deux **PC**, un **Server**.

```text
 PC-A 192.168.10.10 ─ Fa0/1 ┐
                            ├─ SW ─ Fa0/24 trunk ─ GE0/0 R1 (router-on-a-stick)
 Server 192.168.20.80 ─Fa0/2 ┘    VLAN 10 / VLAN 20
```

1. Créez les VLAN 10 et 20 ; Fa0/1 en `access vlan 10`, Fa0/2 en `access vlan 20`,
   Fa0/24 en `trunk` avec `allowed vlan 10,20`. Activez `portfast` sur Fa0/1-2.
2. Sur R1, créez les sous-interfaces :

```text
R1(config)# interface gigabitEthernet 0/0.10
R1(config-subif)# encapsulation dot1Q 10
R1(config-subif)# ip address 192.168.10.1 255.255.255.0
R1(config-subif)# interface gigabitEthernet 0/0.20
R1(config-subif)# encapsulation dot1Q 20
R1(config-subif)# ip address 192.168.20.1 255.255.255.0
R1(config-subif)# interface gigabitEthernet 0/0
R1(config-if)# no shutdown
```

3. Réglez les PC (`192.168.10.10/24` et `192.168.20.80/24`, passerelle `.1`) et
   testez `ping 192.168.20.80` depuis PC-A.

```text
SW# show vlan brief
SW# show interfaces trunk
SW# show spanning-tree
R1# show ip interface brief
R1# show arp
```

```text
10   PC-USER   active   Fa0/1        20   SERVEURS  active   Fa0/2
Fa0/24  on  802.1q  allowed 10,20
PC> ping 192.168.20.80  → 4 réponses sur 4 (inter-VLAN via R1)
```

> ⚠️ Si le ping échoue, contrôlez `encapsulation dot1Q` et l'état du trunk.

---

[← 2. Adressage IPv4, masques et CIDR](02-adressage-ipv4.md) · [Sommaire](../README.md) · [4. TCP et UDP →](04-tcp-udp.md)
