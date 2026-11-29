# VLAN et trunk 802.1Q — fonctionnement

## 1. Cheminement d'une trame

1. PC1 (VLAN 10) émet une trame Ethernet non taguée vers SW1.
2. SW1 reçoit la trame sur un port d'accès du VLAN 10 et associe la MAC source au VLAN 10 dans sa table MAC.
3. La destination est sur SW2 dans le même VLAN : SW1 insère un tag 802.1Q `VID = 10` et transmet sur le trunk.
4. SW2 lit le VID, retire le tag et transmet à PC3 une trame Ethernet classique, sans champ 802.1Q.

⚠️ Le tag est ajouté **à l'émission sur le trunk** et retiré **avant le port d'accès**. Un PC standard branché sur un trunk ne comprendrait pas les trames taguées.

## 2. Créer les VLAN sur IOS

```cisco
SW1# configure terminal
SW1(config)# vlan 10
SW1(config-vlan)# name Comptabilite
SW1(config-vlan)# exit
SW1(config)# vlan 20
SW1(config-vlan)# name Technique
SW1(config-vlan)# end
SW1# show vlan brief
```

⚠️ Un VLAN sans port actif apparaît comme `inactive` dans `show vlan brief` : ce n'est pas une erreur.

## 3. Configurer un port d'accès

```cisco
SW1(config)# interface GigabitEthernet0/2
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# description PC1 du VLAN 10
SW1(config-if)# no shutdown
SW1(config-if)# end
```

## 4. Configurer le trunk

```cisco
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk native vlan 1
SW1(config-if)# switchport trunk allowed vlan 10,20
SW1(config-if)# switchport nonegotiate
SW1(config-if)# no shutdown
SW1(config-if)# end
```

La configuration doit être identique sur SW2. Pour ajouter un VLAN sans écraser la liste autorisée, utilisez `switchport trunk allowed vlan add 30`.

⚠️ Sans le mot-clé `add`, la commande remplace la liste : les VLAN 10 et 20 seraient coupés.

## 5. Apprentissage MAC par VLAN
La table MAC est segmentée par VLAN : une même adresse MAC peut apparaître dans deux VLAN, et le transfert reste limité au VLAN d'origine. Le mode access désactive DTP et fige le port dans son VLAN.

```cisco
SW1# show mac address-table vlan 10
SW1# clear mac address-table dynamic
```

## 6. Vérifications systématiques
| Commande | Information attendue |
|---|---|
| `show vlan brief` | VLAN et ports d'accès associés |
| `show interfaces trunk` | Ports trunk, VLAN natif, VLAN autorisés |
| `show interfaces g0/1 switchport` | Modes administratif et opérationnel |
| `show running-config \| section interface GigabitEthernet0/1` | Configuration exacte du port |
| `show mac address-table vlan 10` | MAC apprises dans le VLAN 10 |

## 7. Diagnostic des pannes courantes

| Symptôme | Cause probable | Correction IOS |
|---|---|---|
| PC1 ne ping pas PC3 | VLAN 10 absent sur SW2 | `vlan 10` sur SW2 |
| Aucune MAC distante | Trunk down/down | `no shutdown`, vérifier le câble |
| Trames mal classées | VLAN natif différent | Aligner `switchport trunk native vlan` |
| VLAN absent du trunk | Liste incomplète | `switchport trunk allowed vlan add 10,20` |

⚠️ Validez avec `copy running-config startup-config` sur chaque commutateur, sinon la configuration est perdue au redémarrage. Le chapitre 08 ajoutera le routage inter-VLAN nécessaire pour que PC1 puisse ping PC2.
