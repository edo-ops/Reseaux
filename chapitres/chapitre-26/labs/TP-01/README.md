# TP-01 — Archivage, comparaison et restauration IOS
## Objectif
Activer l'archive de configuration et le journal des changements sur R1, créer deux snapshots, modifier une interface, comparer les versions avec `show archive config differences`, puis revenir à la version initiale par restauration.
## Matériel Packet Tracer
| Équipement | Modèle | Quantité | Rôle |
|---|---|---|---|
| Routeur | 2911 ou 1941 | 1 | R1, équipement archivé |
| Switch | 3560-24PS | 1 | SW1, voisin de test |
| PC | PC-PT | 1 | Console de configuration |
| Câbles | Straight-Through et console | 2 | R1-SW1, PC-R1 |
## Étapes
### 1. Préparer la topologie
Câbler R1 `g0/0` vers SW1 `g0/1` et le PC vers la console. Appliquer [addressing.md](addressing.md) ; topologie dans [topology.md](topology.md). Vérifier `ping 10.10.1.2`.
### 2. Configuration initiale de R1
```cisco
enable
configure terminal
hostname R1
enable secret Cisco123
interface gigabitEthernet 0/0
 description LAN - vers SW1 g0/1
 ip address 10.10.1.1 255.255.255.0
 no shutdown
 end
copy running-config startup-config
```
### 3. Activer `archive` et `log config`
```cisco
R1# mkdir flash:configs
R1# configure terminal
R1(config)# archive
R1(config-archive)# path flash:configs/R1
R1(config-archive)# maximum 10
R1(config-archive)# write-memory
R1(config-archive)# log config
R1(config-archive-log-cfg)# hidekeys
R1(config-archive-log-cfg)# logging enable
R1(config-archive-log-cfg)# exit
R1(config-archive)# end
R1# copy running-config startup-config
R1# show archive
```
`write-memory` crée le snapshot `R1-1` lors de la sauvegarde. ⚠️ Si `mkdir` est refusé, utiliser `path flash:R1`.
### 4. Journaliser une modification
```cisco
R1# configure terminal
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# no ip redirects
R1# show archive log config all
R1# archive config
```
### 5. Modifier la description
```cisco
R1# configure terminal
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# description LAN - version 2
R1# show running-config | section interface GigabitEthernet0/0
R1# archive config
```
### 6. Comparer les versions
```cisco
R1# show archive config differences flash:configs/R1-1 flash:configs/R1-2
R1# show archive config differences flash:configs/R1-1 system:running-config
R1# show archive config incremental-differences flash:configs/R1-2
```
### 7. Contrôler la cohérence
```cisco
R1# show running-config | include hostname|secret|ip address
R1# show running-config | section interface
R1# show ip interface brief
R1# ping 10.10.1.2
```
### 8. Restaurer la version initiale
```cisco
R1# configure replace flash:configs/R1-1 force
R1# show running-config | section interface GigabitEthernet0/0
```
Si `configure replace` est indisponible, revenir manuellement aux lignes d'origine :
```cisco
R1# configure terminal
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# description LAN - vers SW1 g0/1
R1(config-if)# ip redirects
R1# copy running-config startup-config
```
### 9. Vérifier la persistance
```cisco
R1# show archive config differences flash:configs/R1-1 system:running-config
R1# reload
```
## Résultats attendus
| Vérification | Commande | Résultat attendu |
|---|---|---|
| Archive créée | `show archive` | au moins `R1-1` et `R1-2` |
| Journal actif | `show archive log config all` | `no ip redirects` journalisé |
| Différence lue | `show archive config differences` | lignes `+` et `-` |
| Restauration | `show running-config \| section interface GigabitEthernet0/0` | description d'origine |
| Connectivité | `ping 10.10.1.2` | 5 signaux d'exclamation |
| Persistance | `show startup-config \| include description` | `LAN - vers SW1 g0/1` |
⚠️ `copy flash:configs/R1-1 running-config` fusionne les lignes : ce n'est pas une restauration.
