# TP-01 — Bascule HSRP vers la passerelle virtuelle

## Objectif

Configurer un groupe HSRP version 2 entre R1 et R2 autour de la passerelle virtuelle `192.168.10.254`, vérifier que R1 est `Active`, puis provoquer une bascule avec `shutdown` et confirmer que R2 devient `Active` sans modifier la configuration du PC.

## Matériel Packet Tracer

| Équipement | Quantité | Rôle |
| --- | --- | --- |
| Routeur Cisco 2911 | 2 | R1 et R2, membres du groupe HSRP 10 |
| Switch Cisco 2960 | 1 | SW1, VLAN 1 du LAN des postes |
| PC | 1 | PC1, passerelle `192.168.10.254` |
| Serveur ou routeur distant | 1 | Cible du `ping` derrière le lien WAN |
| Câbles copper straight-through | 3 | PC1–SW1, R1–SW1, R2–SW1 |

Voir [topology.md](topology.md) et [addressing.md](addressing.md). Aucune interface physique ne porte l'adresse `.254`.

## Étapes

### Étape 1 — Adresser le poste et les interfaces
1. Sur PC1 (**Desktop > IP Configuration**) : `192.168.10.10`, masque `255.255.255.0`, passerelle `192.168.10.254`.
2. Configurer R1 :
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 10.0.12.1 255.255.255.252
R1(config-if)# no shutdown
```
3. Configurer R2 :
```cisco
R2(config)# interface GigabitEthernet0/0
R2(config-if)# ip address 192.168.10.2 255.255.255.0
R2(config-if)# no shutdown
R2(config)# interface GigabitEthernet0/1
R2(config-if)# ip address 10.0.12.2 255.255.255.252
R2(config-if)# no shutdown
```
4. Vérifier `show ip interface brief` sur les deux routeurs : les ports doivent être `up/up`.

### Étape 2 — HSRP sur R1 (prioritaire)
5. Activer la version 2, joindre le groupe 10 et suivre le lien WAN :
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# standby version 2
R1(config-if)# standby 10 ip 192.168.10.254
R1(config-if)# standby 10 priority 110
R1(config-if)# standby 10 preempt
R1(config-if)# standby 10 track GigabitEthernet0/1 30
```
6. Contrôler : `show standby brief`. R1 doit être `Active` avec la priorité `110`.

### Étape 3 — HSRP sur R2 (veille)
7. Rejoindre le **même** groupe avec la même VIP et la même version :
```cisco
R2(config)# interface GigabitEthernet0/0
R2(config-if)# standby version 2
R2(config-if)# standby 10 ip 192.168.10.254
R2(config-if)# standby 10 priority 100
R2(config-if)# standby 10 preempt
```
8. Contrôler : `show standby brief`. R2 doit être `Standby` avec la priorité `100`.

### Étape 4 — Connectivité nominale
9. Depuis PC1 : `ping 192.168.10.254` puis `ping 10.0.12.1` : les deux doivent réussir.
10. Depuis l'invite du PC, `arp -a` affiche la MAC virtuelle associée à `.254`, différente de la MAC réelle de `G0/0` de R1.

### Étape 5 — Bascule provoquée
11. Couper l'interface LAN de R1 :
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# shutdown
```
12. Après quelques secondes, sur R2 :
```cisco
R2# show standby brief
R2# show standby
```
13. R2 doit être `Active`. Le `ping 192.168.10.254` depuis PC1 reprend après une courte interruption.
14. Rétablir R1 avec `no shutdown` sur `G0/0` : grâce à `preempt`, R1 redevient `Active` et R2 repasse `Standby`.
15. (Option) Couper seulement `G0/1` de R1 : le `track` retire 30 points (priorité `80`) et R2 devient actif sans coupure du LAN.

### Étape 6 — Aperçu VRRP
16. Équivalents : `vrrp 10 ip 192.168.10.254`, `vrrp 10 priority 110` et `show vrrp`. Ne pas activer VRRP et HSRP en même temps sur le même groupe.

## Résultats attendus

| Commande | Résultat attendu |
| --- | --- |
| `show standby brief` sur R1 | Groupe 10, version 2, priorité 110, état `Active` |
| `show standby brief` sur R2 | Groupe 10, version 2, priorité 100, état `Standby` |
| `show standby` | VIP `192.168.10.254`, MAC virtuelle et timers visibles |
| `ping 192.168.10.254` depuis PC1 | Réussite avant et après bascule |
| `show vrrp` (aperçu) | `Master` / `Backup` si VRRP est configuré à la place |

## Annexes
- Configuration complète : [running-config.txt](configurations/running-config.txt).
- Théorie : [../../cours/concepts.md](../../cours/concepts.md).
