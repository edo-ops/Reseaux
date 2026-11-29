# TP-01 — Inventaire, voisins CDP et sauvegarde IOS
## Objectif
Construire une miniature de réseau dans Cisco Packet Tracer, puis utiliser les commandes IOS pour inventorier les équipements, vérifier la topologie par CDP/LLDP, sauvegarder la configuration et contrôler le comportement après rechargement.
## Matériel Packet Tracer
| Équipement | Modèle | Quantité | Rôle |
|---|---|---|---|
| Routeur | 2911 ou 1941 | 1 | R1, passerelle du LAN |
| Switch | 3560-24PS | 1 | SW1, commutation du LAN |
| PC | PC-PT | 1 | Poste utilisateur et console |
| Câbles | Straight-Through et console | 3 | R1-SW1, SW1-PC, PC-R1 |
## Étapes
### 1. Câbler le réseau
Relier R1 `GigabitEthernet0/0` à SW1 `GigabitEthernet0/1`, le PC à SW1 `GigabitEthernet0/2`, puis la console du PC à R1. Voir [topology.md](topology.md) et [addressing.md](addressing.md).
### 2. Configurer R1
```cisco
enable
configure terminal
hostname R1
enable secret Cisco123
interface gigabitEthernet 0/0
 ip address 10.10.1.1 255.255.255.0
 no shutdown
 end
copy running-config startup-config
```
### 3. Configurer SW1
```cisco
enable
configure terminal
hostname SW1
interface gigabitEthernet 0/1
 no switchport
 ip address 10.10.1.2 255.255.255.0
 no shutdown
 end
ip default-gateway 10.10.1.1
cdp run
lldp run
copy running-config startup-config
```
⚠️ `no switchport` sur le 3560 est un choix de TP : sur un switch réel, placer l'adresse de gestion sur `interface vlan 1`.
### 4. Configurer le PC
Desktop > IP Configuration : IPv4 10.10.1.10, masque 255.255.255.0, passerelle 10.10.1.1.
### 5. Découvrir l'aide IOS
```cisco
R1# ?
R1# show running-config ?
R1# show running-config | include hostname
```
### 6. Réaliser l'inventaire
```cisco
R1# show version
R1# show inventory
R1# show processes cpu
R1# show memory statistics
```
Relever version IOS, uptime, PID, numéro de série, CPU sur 5 minutes et plus grand bloc libre.
### 7. Observer le voisinage
```cisco
R1# show cdp neighbors
R1# show cdp neighbors detail
R1# show lldp neighbors
SW1# show cdp neighbors
```
R1 doit voir `SW1` sur `Gig 0/0` ; SW1 annonce `Gig 0/1`.
### 8. Modifier puis sauvegarder
```cisco
R1# configure terminal
R1(config)# interface loopback 0
R1(config-if)# ip address 172.16.255.1 255.255.255.255
R1(config-if)# description Administration
R1(config-if)# end
R1# show running-config | section interface Loopback0
R1# copy running-config startup-config
R1# show startup-config | section interface Loopback0
```
Comparer les deux sorties : le loopback apparaît dans les deux cas.
### 9. Recharger et valider
```cisco
R1# reload
R1# show ip interface brief
R1# show version
```
Le loopback reste présent et `show version` indique `System returned to ROM by reload`.
### 10. Produire un support global
```cisco
R1# show tech-support
R1# show tech-support | redirect flash:techsupport.txt
```
## Résultats attendus
| Vérification | Commande | Résultat attendu |
|---|---|---|
| Interface active | `show ip interface brief` | `g0/0` up/up, 10.10.1.1 |
| Connectivité | `ping 10.10.1.2` | 5 signaux d'exclamation |
| Inventaire | `show inventory` | PID `CISCO2911` et SN renseignés |
| Voisin CDP | `show cdp neighbors` | `SW1`, port local `Gig 0/0` |
| Loopback | `show ip interface brief` | `Loopback0` 172.16.255.1 up/up |
| Persistance | `show startup-config \| include Loopback` | description `Administration` |
| Rechargement | `show version` | `returned to ROM by reload` |
⚠️ Sans `copy running-config startup-config` avant `reload`, le loopback disparaît.
