# TP-01 — Panne de trunk à diagnostiquer et réparer
## Objectif
Appliquer les six étapes du dépannage sur une panne volontaire : le VLAN 10 n'est pas autorisé sur le trunk entre SW1 et SW2. Diagnostiquer sans deviner, corriger une seule variable, puis rédiger le rapport d'incident.
## Matériel Packet Tracer
| Équipement | Modèle | Quantité | Rôle |
|---|---|---|---|
| Routeur | 2911 | 1 | R1, passerelle du VLAN 10 |
| Switch | 3560-24PS | 2 | SW1 et SW2 |
| PC | PC-PT | 2 | PC1 et PC2 dans le VLAN 10 |
| Câbles | Straight-Through | 4 | R1-SW1, SW1-SW2, SW1-PC1, SW2-PC2 |
## Étapes
### 1. Monter la topologie saine
Câbler selon [topology.md](topology.md) et appliquer [addressing.md](addressing.md). Utiliser les configurations de [running-config.txt](configurations/running-config.txt) : les interfaces, le VLAN 10 et le trunk sont déjà déclarés.
### 2. Vérifier le fonctionnement normal
```cisco
SW1# show ip interface brief
SW1# show vlan brief
SW1# show interfaces trunk
PC1> ping 192.168.10.20
```
Les cinq réponses au `ping` valident l'état de référence. Noter la liste « Vlans allowed on trunk » de SW1.
### 3. Introduire la panne volontaire
```cisco
SW1# configure terminal
SW1(config)# interface gigabitEthernet 0/1
SW1(config-if)# switchport trunk allowed vlan 20
SW1(config-if)# end
SW1# show interfaces trunk
```
Le VLAN 10 a disparu de la liste autorisée sur SW1 ; le lien reste pourtant `up/up`.
### 4. Délimiter l'incident
```cisco
R1# show clock
R1# show logging | include %LINK|%LINEPROTO
```
Constater : PC1 répond à R1, PC2 ne répond plus à R1 ni à PC1. Aucun changement de câblage, aucun message de liaison dans les logs : le défaut est logical, pas physique.
### 5. Observer les couches 1 et 2
```cisco
SW2# show ip interface brief
SW2# show interfaces gigabitEthernet 0/1
SW2# show vlan brief
SW2# show interfaces trunk
SW1# show interfaces trunk
SW1# show cdp neighbors
```
Comparer les deux côtés du trunk : SW2 autorise `10,20`, SW1 autorise seulement `20`. Le VLAN 10 existe bien dans `show vlan brief` des deux switches.
### 6. Vérifier la couche 3 et les services
```cisco
R1# show ip route
R1# ping 192.168.10.10
R1# ping 192.168.10.20
R1# show access-lists
```
R1 a une route connectée vers `192.168.10.0/24` et répond à PC1 : la couche 3 est saine. Aucune ACL n'est appliquée, donc la sécurité n'est pas en cause.
### 7. Corriger une seule variable
```cisco
SW1# configure terminal
SW1(config)# interface gigabitEthernet 0/1
SW1(config-if)# switchport trunk allowed vlan add 10
SW1(config-if)# end
SW1# show interfaces trunk
SW1# copy running-config startup-config
```
Une seule commande IOS rétablit le VLAN 10 sur le trunk. Ne pas toucher aux adresses ni aux routes.
### 8. Vérifier la résolution
```cisco
PC2> ping 192.168.10.1
PC2> ping 192.168.10.10
SW2# show mac address-table vlan 10
R1# show ip interface brief
```
Cinq réponses aux deux `ping` et présence des adresses MAC des PC dans le VLAN 10 confirment la réparation.
## Rapport d'incident à compléter
| Champ | Contenu attendu |
|---|---|
| Date et heure | relevées avec `show clock` |
| Service touché | connectivité VLAN 10 entre PC1 et PC2 |
| Symptôme | `ping` de PC2 vers 192.168.10.1 sans réponse |
| Périmètre | PC2 et SW2 uniquement ; PC1 et R1 normaux |
| Couche 1/2 | trunk `up/up` mais VLAN 10 absent côté SW1 |
| Couche 3 | route connectée présente sur R1, aucune ACL |
| Cause racine | `switchport trunk allowed vlan 20` sur SW1 g0/1 |
| Correctif | `switchport trunk allowed vlan add 10` |
| Vérification | `ping` PC2 vers .1 et .10 : 5 réponses |
| Livrables | journal ci-dessus, plan d'adressage, diagramme à jour |
⚠️ Ne pas lancer `debug` sur toute la table : si nécessaire, filtrer avec une ACL et terminer par `undebug all`.
