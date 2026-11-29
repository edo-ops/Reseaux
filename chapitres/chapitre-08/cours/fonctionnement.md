# Routage inter-VLAN — fonctionnement

## 1. Cheminement d'un paquet PC1 vers PC2
1. PC1 (192.168.10.10) compare la destination 192.168.20.10 à son propre réseau : elle est hors sous-réseau.
2. PC1 envoie une trame à l'adresse MAC de sa passerelle, l'adresse physique de `G0/0.10` du routeur.
3. SW1 reçoit la trame sur un port d'accès du VLAN 10 et l'inonde sur le trunk. La trame porte le tag VID 10.
4. R1 reçoit la trame taguée sur `G0/0` ; la sous-interface `G0/0.10` accepte le VID 10, retire le tag et traite le paquet IPv4.
5. La table de routage désigne le réseau 192.168.20.0/24 comme connecté via `G0/0.20`. Le routeur décrémente le TTL, recalcule le checksum IP et réencapsule le paquet.
6. La trame sort taguée `VID 20` sur le trunk, SW1 la détagge vers le port d'accès de PC2. PC2 reçoit une trame Ethernet classique.

⚠️ L'adresse MAC de la passerelle est celle de l'interface physique du routeur, partagée par toutes les sous-interfaces. Les sons ARP des deux VLAN utilisent donc la même adresse MAC.

## 2. Configurer le router-on-a-stick
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface GigabitEthernet0/0.10
R1(config-subif)# encapsulation dot1q 10
R1(config-subif)# ip address 192.168.10.1 255.255.255.0
R1(config-subif)# exit
R1(config)# interface GigabitEthernet0/0.20
R1(config-subif)# encapsulation dot1q 20
R1(config-subif)# ip address 192.168.20.1 255.255.255.0
R1(config-subif)# end
```
Sur le commutateur, le port vers le routeur doit être trunk et autoriser les deux VLAN (voir chapitre 07).

```cisco
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk allowed vlan 10,20
SW1(config-if)# no shutdown
SW1(config-if)# end
```
⚠️ Ne configurez **jamais** `ip address` sur `GigabitEthernet0/0` : IOS refuserait ensuite la création des sous-interfaces.

## 3. VLAN natif sur le routeur
Si le VLAN natif du trunk est le VLAN 1, les trames non taguées sont traitées par une sous-interface configurée avec `interface GigabitEthernet0/0.1`, `encapsulation dot1q 1 native` puis `ip address 192.168.1.1 255.255.255.0`.

## 4. Variante SVI sur commutateur Layer 3
```cisco
SW1(config)# ip routing
SW1(config)# vlan 10
SW1(config-vlan)# exit
SW1(config)# interface Vlan10
SW1(config-if)# ip address 192.168.10.1 255.255.255.0
SW1(config-if)# no shutdown
SW1(config-if)# exit
SW1(config)# interface Vlan20
SW1(config-if)# ip address 192.168.20.1 255.255.255.0
SW1(config-if)# no shutdown
SW1(config-if)# end
```
Une SVI passe `up/up` seulement si au moins un port du VLAN est actif.

## 5. Vérifications
| Commande | Information clé |
|---|---|
| `show ip interface brief` | Sous-interfaces ou SVI `up/up` |
| `show ip route` | Routes connectées vers 192.168.10.0/24 et 192.168.20.0/24 |
| `show vlans` | VID et compteurs par sous-interface sur le routeur |
| `show arp` | Correspondance IP/MAC de la passerelle |

```cisco
R1# show ip interface brief
R1# show ip route
R1# show vlans
SW1# show vlans
```
## 6. Pannes fréquentes
| Symptôme | Cause | Action IOS |
|---|---|---|
| Sous-interface `down/down` | Interface physique éteinte | `no shutdown` sur `G0/0` |
| Sous-interface `up/down` | VLAN absent ou trunk mal autorisé | `vlan 10` et `switchport trunk allowed vlan add 10` |
| Ping inter-VLAN échoue | Passerelle PC erronée | Corriger l'IP Configuration du PC |
| `show ip route` vide de routes connectées | Sous-interface sans IP | `ip address` puis `no shutdown` |

⚠️ Pensez à `copy running-config startup-config` sur le routeur et les commutateurs une fois les pings validés.
