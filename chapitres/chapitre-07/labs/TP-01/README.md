# TP 01 — VLAN et trunk 802.1Q entre deux commutateurs

## Objectif
Créer deux VLAN sur deux commutateurs Cisco, les relier par un trunk 802.1Q, puis vérifier que les postes d'un même VLAN communiquent à travers le trunk tandis que les postes de VLAN différents restent isolés.

## Matériel Cisco Packet Tracer
| Équipement | Quantité |
|---|---|
| Commutateur 2960-24TT (`SW1`, `SW2`) | 2 |
| PC-PT (`PC1` à `PC4`) | 4 |
| Câbles Copper Straight-Through | 4 |
| Câble Copper Cross-Over pour le trunk | 1 |

Documents associés : [topologie](topology.md), [adressage](addressing.md), [configurations IOS](configurations/running-config.txt).

![Topologie du lab — vue d'ensemble](topology.png)

*Schéma Mermaid détaillé : [topology.md](topology.md).*

## Étapes

### 1. Monter la topologie
Câblez selon la [topologie](topology.md) : `SW1 G0/1 - SW2 G0/1` pour le trunk, PC1 et PC2 sur `G0/2` et `G0/3` de SW1, PC3 et PC4 sur `G0/2` et `G0/3` de SW2.

### 2. Configurer les adresses IP des PC
Dans `Desktop` > `IP Configuration`, saisissez les valeurs du [plan d'adressage](addressing.md). La passerelle `.1` est renseignée mais pas encore active : aucun routeur n'est présent dans ce TP.

### 3. Créer les VLAN sur les deux commutateurs
```cisco
SW1(config)# vlan 10
SW1(config-vlan)# name Comptabilite
SW1(config-vlan)# exit
SW1(config)# vlan 20
SW1(config-vlan)# name Technique
SW1(config-vlan)# end
```
Répétez la séquence sur `SW2`. ⚠️ Sans le VLAN 10 sur SW2, le tag VID 10 n'a aucune correspondance locale.

### 4. Configurer les ports d'accès
Sur SW1 :
```cisco
SW1(config)# interface GigabitEthernet0/2
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# no shutdown
SW1(config-if)# exit
SW1(config)# interface GigabitEthernet0/3
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 20
SW1(config-if)# no shutdown
SW1(config-if)# end
```
Sur SW2, appliquez les mêmes commandes : `G0/2` en VLAN 10 pour PC3 et `G0/3` en VLAN 20 pour PC4.

### 5. Configurer le trunk sur SW1 et SW2
```cisco
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk native vlan 1
SW1(config-if)# switchport trunk allowed vlan 10,20
SW1(config-if)# switchport nonegotiate
SW1(config-if)# no shutdown
SW1(config-if)# end
```
Reprenez les sept lignes sur `SW2` en remplaçant le prompt `SW1` par `SW2` : les deux extrémités doivent avoir le même VLAN natif et la même liste autorisée.

### 6. Vérifier la couche 2
```cisco
SW1# show vlan brief
SW1# show interfaces trunk
SW1# show interfaces GigabitEthernet0/1 switchport
SW1# show mac address-table vlan 10
SW2# show interfaces trunk
```
`show vlan brief` doit montrer `G0/2` en VLAN 10 et `G0/3` en VLAN 20 sur chaque commutateur ; `show interfaces trunk` doit indiquer `G0/1` trunk, natif 1, VLAN 10 et 20 autorisés.

### 7. Tester la connectivité
Depuis `Desktop` > `Command Prompt` des PC :
```cisco
C:\> ping 192.168.10.11
C:\> ping 192.168.20.10
C:\> ping 192.168.20.11
```
Patientez quelques secondes : l'apprentissage MAC et la résolution ARP sont dynamiques.

## Résultats attendus
| Test | Résultat | Explication |
|---|---|---|
| PC1 vers PC3 (192.168.10.11) | 4 réponses ICMP | Même VLAN 10 via le trunk |
| PC4 vers PC2 (192.168.20.10) | 4 réponses ICMP | Même VLAN 20 via le trunk |
| PC1 vers PC2 (192.168.20.10) | Échec | VLAN différents, aucun routage |
| PC1 vers PC4 (192.168.20.11) | Échec | VLAN différents, aucun routage |
| `show mac address-table vlan 10` | MAC de PC1 et PC3 | Apprentissage dans le VLAN 10 |

⚠️ Un échec de ping **intra-VLAN** n'est pas normal : contrôlez `show interfaces trunk` puis les adresses des PC.

## Sauvegarde
```cisco
SW1# copy running-config startup-config
SW2# copy running-config startup-config
```
Enregistrez aussi le fichier `.pkt`. Le chapitre 08 reprendra cette topologie pour ajouter le routage inter-VLAN.
