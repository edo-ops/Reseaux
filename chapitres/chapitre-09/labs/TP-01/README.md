# TP 01 — STP et RSTP en triangle

## Objectif
Construire une boucle physique entre trois commutateurs, identifier le root bridge et les rôles de ports, puis observer la bascule du lien redondant après coupure d'un chemin.

## Matériel Cisco Packet Tracer
| Équipement | Quantité |
|---|---|
| Commutateur 2960-24TT (`SW1`, `SW2`, `SW3`) | 3 |
| PC-PT (`PC1`, `PC2`, `PC3`) | 3 |
| Câbles Copper Cross-Over entre commutateurs | 3 |
| Câbles Copper Straight-Through vers les PC | 3 |

Documents associés : [topologie](topology.md), [adressage](addressing.md), [configurations IOS](configurations/running-config.txt).

## Étapes

### 1. Monter la topologie en triangle
Reliez `SW1 G0/1 - SW2 G0/1`, `SW2 G0/2 - SW3 G0/2` et `SW3 G0/1 - SW1 G0/2`. Branchez PC1 sur `SW1 G0/3`, PC2 sur `SW2 G0/3` et PC3 sur `SW3 G0/3`. Laissez les trois liens actifs : STP doit neutraliser la boucle.

### 2. Configurer les PC
Dans `Desktop` > `IP Configuration`, attribuez 192.168.1.10, 192.168.1.11 et 192.168.1.12 avec le masque 255.255.255.0. Aucune passerelle n'est nécessaire.

### 3. Activer RSTP et choisir la racine
```cisco
SW1(config)# spanning-tree mode rapid-pvst
SW1(config)# spanning-tree vlan 1 priority 4096
SW2(config)# spanning-tree mode rapid-pvst
SW2(config)# spanning-tree vlan 1 priority 8192
SW3(config)# spanning-tree mode rapid-pvst
```
SW3 garde la priorité par défaut 32768 : SW1 est donc élu root bridge de façon déterministe.

### 4. Configurer les liens et les ports d'accès
Sur chaque commutateur, configurez `G0/1` et `G0/2` en `switchport mode trunk` avec `no shutdown`, puis les ports `G0/3` vers les PC en `switchport mode access` avec `no shutdown`.

```cisco
SW1(config)# spanning-tree portfast default
SW1(config)# spanning-tree portfast bpduguard default
SW1(config)# interface GigabitEthernet0/3
SW1(config-if)# spanning-tree portfast
SW1(config-if)# spanning-tree bpduguard enable
SW1(config-if)# end
```
Répétez sur SW2 et SW3. Le PortFast global ne concerne que les ports d'accès : les trunks entre commutateurs restent des ports non-edge.

### 5. Identifier la racine et les rôles
```cisco
SW1# show spanning-tree vlan 1
SW2# show spanning-tree vlan 1
SW3# show spanning-tree vlan 1
SW3# show spanning-tree interface GigabitEthernet0/2
```
SW1 doit s'annoncer `This bridge is the root`. Sur SW2 et SW3, `G0/1` est root port. Sur le segment SW2-SW3, `G0/2` de SW2 est designated et `G0/2` de SW3 est alternate en `Discarding`.

### 6. Tester la connectivité initiale
```cisco
C:\> ping 192.168.1.11
C:\> ping 192.168.1.12
```
Depuis PC1, les deux pings réussissent : le trafic vers PC3 passe par `SW1 - SW3`, et le trafic vers PC2 par `SW1 - SW2`. Le port alternate de SW3 empêche la boucle.

### 7. Couper le lien SW1-SW2 et observer la bascule
```cisco
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# shutdown
SW1(config-if)# end
SW3# show spanning-tree vlan 1
SW2# show spanning-tree vlan 1
```
Le port `G0/2` de SW3 devient root port en `Forwarding` ; `G0/2` de SW2 devient designated. Relancez les pings depuis PC1 : après une courte interruption, ils réussissent via le chemin `SW1 - SW3 - SW2`.

### 8. Restaurer et comparer avec 802.1D
```cisco
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# no shutdown
SW1(config)# spanning-tree mode pvst
```
Appliquez `spanning-tree mode pvst` sur SW2 et SW3 : la convergence après coupure devient nettement plus lente (environ 30 secondes). Revenez ensuite en `rapid-pvst` sur les trois commutateurs.

## Résultats attendus
| Observation | Résultat |
|---|---|
| `show spanning-tree vlan 1` sur SW1 | `This bridge is the root`, priorité 4096 |
| Rôle de SW2 G0/1 | Root, Forwarding |
| Rôle de SW3 G0/2 avant coupure | Alternate, Discarding |
| Rôle de SW3 G0/2 après coupure | Root, Forwarding |
| Pings PC1 vers PC2 et PC3 | Réussite avant et après coupure |
| `show spanning-tree summary` | Mode `rapid-pvst` actif |

⚠️ Si deux ports d'un même segment restent `FWD`, vérifiez le mode STP et les priorités : une boucle de couche 2 est active.

## Sauvegarde
```cisco
SW1# copy running-config startup-config
SW2# copy running-config startup-config
SW3# copy running-config startup-config
```
Enregistrez le fichier `.pkt` après être revenu en mode `rapid-pvst`.
