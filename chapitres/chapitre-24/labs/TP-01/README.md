# TP-01 — Superviser R1 depuis un serveur Packet Tracer

## Objectif

Activer les services SYSLOG et NTP sur un serveur générique de Cisco Packet Tracer, configurer SNMP en lecture seule sur R1, faire parvenir ses journaux au serveur, synchroniser l'horloge du routeur, puis vérifier l'ensemble avec les commandes `show` du cours.

⚠️ Selon la version de Packet Tracer, les traps SNMP sont parfois acceptées côté IOS sans être affichées côté serveur. La validation s'appuie sur la configuration IOS et sur les onglets **Services > SYSLOG** et **NTP**.

## Matériel Packet Tracer

| Équipement | Quantité | Rôle |
| --- | --- | --- |
| Routeur Cisco 2911 | 1 | R1, agent SNMP, client syslog et client NTP |
| Switch Cisco 2960 | 1 | SW1, VLAN 1 de supervision |
| Serveur générique | 1 | Services SYSLOG et NTP, destination des traps |
| PC | 1 | PC1, poste d'administration et test `ping` |
| Câbles copper straight-through | 3 | R1–SW1, serveur–SW1, PC1–SW1 |

Voir [topology.md](topology.md) et [addressing.md](addressing.md) : serveur `192.168.10.50`, R1 `192.168.10.1`, PC1 `192.168.10.10`.

![Topologie du lab — vue d'ensemble](topology.png)

*Schéma Mermaid détaillé : [topology.md](topology.md).*

## Étapes
### Étape 1 — Câbler et adresser
1. Relier R1 `G0/0` à `Fa0/1`, le serveur à `Fa0/2` et PC1 à `Fa0/3` de SW1.
2. Sur le serveur (**Desktop > IP Configuration**) : `192.168.10.50`, masque `255.255.255.0`, passerelle `192.168.10.1`. Sur PC1 : `192.168.10.10`, même masque, passerelle `192.168.10.1`.
3. Configurer R1 :
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1# show ip interface brief
```
### Étape 2 — Activer les services du serveur
4. Sur le serveur, onglet **Services > SYSLOG** : activer le service et laisser l'affichage ouvert.
5. Dans **Services > NTP** : activer le service. Le serveur devient la référence de temps du LAN.
6. Depuis PC1, `ping 192.168.10.50` doit réussir.
### Étape 3 — Horodatage et SNMP
7. Activer les horodatages et la communauté de lecture seule :
```cisco
R1(config)# service timestamps log datetime msec
R1(config)# snmp-server community SurveillanceRO RO
R1(config)# snmp-server location Baie-Principale
R1(config)# snmp-server host 192.168.10.50 traps SurveillanceRO
R1(config)# snmp-server enable traps
```
8. Vérifier :
```cisco
R1# show snmp
R1# show snmp host
```
⚠️ N'ajoutez pas de communauté `RW` pendant ce TP : la lecture seule suffit.
### Étape 4 — Centraliser les logs
9. Configurer la destination, le filtre et le tampon local :
```cisco
R1(config)# logging host 192.168.10.50
R1(config)# logging trap informational
R1(config)# logging source-interface GigabitEthernet0/0
R1(config)# logging buffered 16384 informational
R1(config)# logging on
R1# show logging
```
10. Repérer dans `show logging` la ligne `Logging to 192.168.10.50` et le niveau `informational`.
### Étape 5 — Synchroniser l'horloge
11. Déclarer le serveur NTP :
```cisco
R1(config)# ntp server 192.168.10.50
R1(config)# ntp source GigabitEthernet0/0
R1# show ntp status
R1# show ntp associations
```
12. Attendre la convergence : `Clock is synchronized` et un `*` devant `192.168.10.50` dans `show ntp associations`.
13. (Aperçu) Sur un autre routeur, `ntp master 3` en ferait une source de stratum 3.
### Étape 6 — Générer un événement et vérifier
14. Provoquer un changement d'état :
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# shutdown
R1(config-if)# no shutdown
```
15. Observer le message dans l'onglet **SYSLOG** du serveur et confirmer avec `show logging`.
16. Contrôler et sauvegarder :
```cisco
R1# show processes cpu history
R1# show interfaces counters errors
R1# show interfaces status
R1# copy running-config startup-config
```
## Résultats attendus

| Vérification | Résultat attendu |
| --- | --- |
| `show snmp` | Communauté `SurveillanceRO` en `RO`, emplacement visible |
| `show snmp host` | Hôte `192.168.10.50`, communauté, type `traps` |
| `show logging` | `Logging to 192.168.10.50`, niveau `informational`, messages horodatés |
| Onglet SYSLOG du serveur | Messages reçus après `shutdown` / `no shutdown` |
| `show ntp status` | `Clock is synchronized` |
| `show ntp associations` | `*` devant `192.168.10.50` |
| `show interfaces counters errors` | Aucune erreur CRC sur `G0/0` |
## Annexes
- Configuration complète : [running-config.txt](configurations/running-config.txt).
- Théorie : [../../cours/concepts.md](../../cours/concepts.md).
