# TP 01 — Routage inter-VLAN par router-on-a-stick

## Objectif
Configurer un routeur R1 avec deux sous-interfaces 802.1Q pour assurer le routage entre les VLAN 10 et 20, puis vérifier les pings inter-VLAN et l'état de la table de routage.

## Matériel Cisco Packet Tracer
| Équipement | Quantité |
|---|---|
| Routeur 2911 (`R1`) | 1 |
| Commutateur 2960-24TT (`SW1`, `SW2`) | 2 |
| PC-PT (`PC1` à `PC4`) | 4 |
| Câbles Copper Straight-Through | 5 |
| Câble Copper Cross-Over entre SW1 et SW2 | 1 |

Documents associés : [topologie](topology.md), [adressage](addressing.md), [configurations IOS](configurations/running-config.txt).

## Étapes

### 1. Monter la topologie
Câblez selon la [topologie](topology.md) : `R1 G0/0 - SW1 G0/1`, `SW1 G0/2 - SW2 G0/1`, puis les PC sur les ports d'accès indiqués.

### 2. Configurer les adresses des PC
Dans `Desktop` > `IP Configuration`, appliquez le [plan d'adressage](addressing.md). La passerelle est **192.168.10.1** pour PC1 et PC3, **192.168.20.1** pour PC2 et PC4.

### 3. Préparer la commutation
Sur SW1 et SW2, créez `vlan 10` (nom `Comptabilite`) et `vlan 20` (nom `Technique`). Configurez les ports d'accès (`SW1 G0/3` et `SW2 G0/2` en VLAN 10 ; `SW1 G0/4` et `SW2 G0/3` en VLAN 20) avec `switchport mode access`, `switchport access vlan <id>` et `no shutdown`.

```cisco
SW1(config)# interface GigabitEthernet0/2
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk allowed vlan 10,20
SW1(config-if)# no shutdown
SW1(config-if)# end
```
Configurez de la même manière `G0/1` de SW1 vers R1 et `G0/1` de SW2 vers SW1. Vérifiez avec `show vlan brief` et `show interfaces trunk`.

### 4. Configurer le router-on-a-stick
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# no ip address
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
⚠️ Aucune adresse IP sur l'interface physique `G0/0` : elle n'est que le support des sous-interfaces.

### 5. Vérifier le routage
```cisco
R1# show ip interface brief
R1# show ip route
R1# show vlans
SW1# show interfaces trunk
SW2# show vlan brief
```
`show ip interface brief` affiche `GigabitEthernet0/0.10` et `.20` en `up/up`. `show ip route` contient deux routes connectées `C` vers 192.168.10.0/24 et 192.168.20.0/24. `show vlans` associe chaque VID à sa sous-interface.

### 6. Tester les pings
Depuis `Desktop` > `Command Prompt` :
```cisco
C:\> ping 192.168.20.10
C:\> ping 192.168.10.11
C:\> ping 192.168.20.11
```
Le premier ping vérifie le changement de VLAN, les deux suivants confirment le trunk entre SW1 et SW2.

## Résultats attendus
| Test | Résultat | Explication |
|---|---|---|
| PC1 vers PC2 (192.168.20.10) | 4 réponses ICMP | Routage via `G0/0.10` puis `G0/0.20` |
| PC1 vers PC3 (192.168.10.11) | 4 réponses ICMP | Même VLAN 10 à travers les deux commutateurs |
| PC4 vers PC1 (192.168.10.10) | 4 réponses ICMP | Routage via `G0/0.20` puis `G0/0.10` |
| `show ip route` sur R1 | 2 routes connectées | Une par sous-interface active |
| `show vlans` sur R1 | VID 10 et 20 visibles | Encapsulation correcte |

⚠️ Si une sous-interface est `up/down`, vérifiez le VLAN sur les commutateurs et la liste `allowed vlan` du trunk.

## Sauvegarde
```cisco
R1# copy running-config startup-config
SW1# copy running-config startup-config
SW2# copy running-config startup-config
```
Enregistrez le fichier `.pkt` : il servira de base aux chapitres suivants.
