# TP-01 — Prioriser une classe DSCP EF

## Objectif

Construire une chaîne MQC entre R1 et R2 : classifier le trafic marqué `DSCP EF`, lui réserver une file de priorité stricte sur le lien WAN, laisser le reste en best effort, puis vérifier la politique avec les commandes `show` de Cisco IOS.

⚠️ Le support QoS est partiel dans Cisco Packet Tracer : la configuration MQC est vérifiable, mais la priorisation réelle et les compteurs peuvent ne pas être simulés.

## Matériel Packet Tracer

| Équipement | Quantité | Rôle |
| --- | --- | --- |
| Routeur Cisco 2911 | 2 | R1 (sortie WAN) et R2 (réception) |
| Switch Cisco 2960 | 2 | SW1 et SW2, extension des LAN |
| PC | 2 | PC1 (source voix simulée) et PC2 (destinataire) |
| Câbles copper straight-through | 4 | PC vers switch, switch vers routeur |
| Câble Ethernet | 1 | Lien WAN 10.0.12.0/30 entre R1 et R2 |

Voir [topology.md](topology.md) et [addressing.md](addressing.md). R1 utilise `G0/0` côté LAN et `G0/1` côté WAN.

## Étapes
### Étape 1 — Adresser les postes et les routeurs
1. Sur PC1 (**Desktop > IP Configuration**) : `192.168.10.10`, masque `255.255.255.0`, passerelle `192.168.10.1`. Sur PC2 : `192.168.20.10`, masque identique, passerelle `192.168.20.1`.
2. Câbler PC1–SW1, SW1–R1, R1–R2, R2–SW2, SW2–PC2 selon la topologie.
3. Configurer R1 :
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 10.0.12.1 255.255.255.252
R1(config-if)# no shutdown
R1(config)# ip route 192.168.20.0 255.255.255.0 10.0.12.2
```
4. Configurer R2 symétriquement :
```cisco
R2(config)# interface GigabitEthernet0/0
R2(config-if)# ip address 10.0.12.2 255.255.255.252
R2(config-if)# no shutdown
R2(config)# interface GigabitEthernet0/1
R2(config-if)# ip address 192.168.20.1 255.255.255.0
R2(config-if)# no shutdown
R2(config)# ip route 192.168.10.0 255.255.255.0 10.0.12.1
```
5. Contrôler `show ip interface brief` sur les deux routeurs : les interfaces doivent être `up/up`.
### Étape 2 — Classer le trafic EF
6. Créer la classe sur R1 :
```cisco
R1(config)# class-map match-any CM_VOIX_EF
R1(config-cmap)# match dscp ef
R1# show class-map CM_VOIX_EF
```
### Étape 3 — Prioriser sur le lien WAN
7. Construire puis appliquer la politique sortante sur `G0/1` :
```cisco
R1(config)# policy-map PM_WAN_QOS
R1(config-pmap)# class CM_VOIX_EF
R1(config-pmap-c)# priority 128
R1(config-pmap-c)# exit
R1(config-pmap)# class class-default
R1(config-pmap-c)# fair-queue
R1(config)# interface GigabitEthernet0/1
R1(config-if)# service-policy output PM_WAN_QOS
```
### Étape 4 — Marquer la source (aperçu)
8. Marquer le trafic venant de PC1 en entrée de R1 :
```cisco
R1(config)# access-list 10 permit host 192.168.10.10
R1(config)# class-map match-any CM_SRC_PC1
R1(config-cmap)# match access-group 10
R1(config)# policy-map PM_MARK_EF
R1(config-pmap)# class CM_SRC_PC1
R1(config-pmap-c)# set dscp ef
R1(config)# interface GigabitEthernet0/0
R1(config-if)# service-policy input PM_MARK_EF
```
⚠️ Selon le modèle simulé, `set dscp` peut être accepté sans marquer réellement le paquet : le contrôle porte sur la configuration.
### Étape 5 — Vérifications
9. Sur R1 :
```cisco
R1# show class-map
R1# show policy-map
R1# show policy-map interface GigabitEthernet0/1
R1# show running-config interface GigabitEthernet0/1
```
10. Lancer `ping 192.168.20.10` depuis PC1 puis observer à nouveau `show policy-map interface GigabitEthernet0/1`.
11. Sauvegarder avec `copy running-config startup-config` sur R1 et R2.

## Résultats attendus

- `show ip interface brief` : interfaces `up/up` et adresses conformes au plan d'adressage.
- `show class-map` : `CM_VOIX_EF` avec `dscp ef`, et `CM_SRC_PC1` avec `access-group 10`.
- `show policy-map` : `priority 128` dans `CM_VOIX_EF`, `fair-queue` dans `class-default`.
- `show policy-map interface GigabitEthernet0/1` : politique en sortie, compteurs parfois nuls dans Packet Tracer.
- Le `ping` PC1 vers PC2 réussit : routage statique correct et trafic ordinaire non bloqué.

## Annexes
- Configuration complète : [running-config.txt](configurations/running-config.txt).
- Théorie : [../../cours/concepts.md](../../cours/concepts.md).
