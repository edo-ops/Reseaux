# TP-01 — Observation des tables MAC et ARP sur un switch 2960

## Objectif du TP

Monter un réseau local de deux PC derrière un switch Cisco 2960 dans Packet Tracer, établir un `ping`, puis observer et interpréter la table d'adresses MAC et le cache ARP à l'aide des commandes IOS `show mac address-table` et `show arp`.

## Matériel Packet Tracer

| Équipement | Modèle Cisco | Quantité | Rôle |
|---|---|---|---|
| Switch | 2960 | 1 | SW1, commutation de niveau 2 et interface de gestion Vlan1 |
| PC | PC-PT | 2 | PC1 et PC2, hôtes du VLAN 1 |
| Câbles | Copper Straight-Through | 2 | PC1-SW1 et PC2-SW1 |

Aucun routeur n'est nécessaire : PC1 et PC2 sont dans le même sous-réseau `192.168.1.0/24`.

## Étapes

### Étape 1 — Construction de la topologie

1. Déposez un switch 2960 et deux PC dans Packet Tracer.
2. Reliez `FastEthernet0` de PC1 au port `FastEthernet0/1` de SW1 avec un câble **Copper Straight-Through**.
3. Reliez `FastEthernet0` de PC2 au port `FastEthernet0/2` de SW1 avec un câble **Copper Straight-Through**.
4. Attendez que les deux liaisons passent au vert en mode Realtime.

### Étape 2 — Configuration IP des hôtes

5. Sur PC1 : **Desktop → IP Configuration**, saisissez `192.168.1.10`, masque `255.255.255.0`. Laissez la passerelle vide.
6. Sur PC2 : **Desktop → IP Configuration**, saisissez `192.168.1.20`, masque `255.255.255.0`. Laissez la passerelle vide. Vérifiez que les deux PC sont dans le même réseau logique.

### Étape 3 — Configuration du switch

8. Ouvrez le CLI de SW1 et configurez l'interface de gestion :

```cisco
Switch> enable
Switch# configure terminal
Switch(config)# hostname SW1
Switch(config)# interface range fastEthernet 0/1 - 2
Switch(config-if-range)# switchport mode access
Switch(config-if-range)# switchport access vlan 1
Switch(config-if-range)# spanning-tree portfast
Switch(config-if-range)# no shutdown
Switch(config-if-range)# exit
Switch(config)# interface vlan 1
Switch(config-if)# ip address 192.168.1.2 255.255.255.0
Switch(config-if)# no shutdown
Switch(config-if)# end
SW1# copy running-config startup-config
```

### Étape 4 — Partir d'un état propre

9. Sur SW1, videz la table MAC et le cache ARP :

```cisco
SW1# clear mac address-table dynamic
SW1# clear arp-cache
SW1# show mac address-table
SW1# show arp
```

10. Observez que la table MAC ne contient que peu ou pas d'entrées dynamiques : l'apprentissage n'a pas encore eu lieu.

### Étape 5 — Générer du trafic et observer les tables

11. Depuis PC1 (**Desktop → Command Prompt**), lancez `ping 192.168.1.20`, puis `ping 192.168.1.2`.
12. Depuis PC2, lancez `ping 192.168.1.10`.
13. Sur SW1, exécutez :

```cisco
SW1# show mac address-table
SW1# show arp
SW1# show interfaces fastEthernet 0/1 counters
SW1# show interfaces status
```

14. Repérez les adresses MAC de PC1 et PC2 associées à `Fa0/1` et `Fa0/2` dans la table MAC.
15. Dans `show arp`, identifiez les correspondances entre `192.168.1.10`, `192.168.1.20` et les adresses MAC vues précédemment.

### Étape 6 — Observation en mode Simulation

16. Passez en mode **Simulation**, filtrez sur ARP uniquement, puis relancez un `ping` de PC1 vers PC2.
17. Cliquez sur la PDU ARP Request : vérifiez l'adresse MAC destination `FF:FF:FF:FF:FF:FF` et le VLAN 1.
18. Cliquez sur la PDU ARP Reply : vérifiez qu'elle est unicast et que le switch la transmet uniquement vers `Fa0/1`.

## Vérifications et résultats attendus

| Commande | Résultat attendu |
|---|---|
| `show mac address-table` | Deux entrées DYNAMIC : MAC de PC1 sur Fa0/1 et MAC de PC2 sur Fa0/2 |
| `show arp` | Entrées pour 192.168.1.10 et 192.168.1.20 avec leur adresse MAC |
| `ping 192.168.1.20` depuis PC1 | 5 réponses, 0 % de perte |
| `show interfaces status` | Ports Fa0/1 et Fa0/2 `connected`, duplex `a-full`, vitesse `a-100` |

⚠️ Si une adresse MAC apparaît sur le mauvais port, vérifiez le câblage physique dans Packet Tracer avant d'incriminer la configuration IOS.

## Livrable attendu

Un compte rendu avec les deux tables recopiées, les adresses MAC des PC, le nombre de trames ARP observées en mode Simulation et une explication du rôle du broadcast dans la résolution ARP.
