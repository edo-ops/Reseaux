# TP-01 — Plan VLSM sur trois routeurs reliés en /30

## Objectif du TP

Construire dans Packet Tracer trois routeurs Cisco reliés par des liens point à point en `/30`, chacun desservant un LAN en `/24`, puis vérifier le plan d'adressage avec `show ip interface` et `show ip route` et la connectivité de bout en bout avec `ping`.

## Matériel Packet Tracer

| Équipement | Modèle Cisco | Quantité | Rôle |
|---|---|---|---|
| Routeur | 1941 | 2 | R1 et R3, deux interfaces GigabitEthernet chacun |
| Routeur | 2911 | 1 | R2, trois interfaces GigabitEthernet |
| PC | PC-PT | 3 | PC1, PC2, PC3, un par LAN |
| Câbles | Copper Straight-Through | 5 | PC1-R1, R1-R2, R2-R3, R2-PC2 et R3-PC3 |

⚠️ Utilisez le modèle **2911** pour R2 : il possède trois interfaces GigabitEthernet intégrées, nécessaires pour deux liens /30 et un LAN.

## Étapes

### Étape 1 — Construction de la topologie

1. Déposez R1 (1941), R2 (2911), R3 (1941) et trois PC dans Packet Tracer, puis reliez-les : PC1-R1, R1-R2, R2-R3, R2-PC2 et R3-PC3.
2. Vérifiez que les cinq liaisons passent au vert en mode Realtime.

### Étape 2 — Configuration de R1

3. Dans le CLI de R1, saisissez :

```cisco
Router> enable
Router# configure terminal
Router(config)# hostname R1
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 10.0.12.1 255.255.255.252
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface gigabitEthernet 0/1
R1(config-if)# ip address 192.168.1.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# ip route 192.168.2.0 255.255.255.0 10.0.12.2
R1(config)# ip route 192.168.3.0 255.255.255.0 10.0.12.2
R1(config)# ip route 10.0.23.0 255.255.255.252 10.0.12.2
R1(config)# end
R1# copy running-config startup-config
```

### Étape 3 — Configuration de R2 et R3

4. Sur R2, appliquez la même séquence `interface` / `ip address` / `no shutdown` que pour R1 avec les adresses du plan : `10.0.12.2/30` sur `GigabitEthernet0/0`, `10.0.23.1/30` sur `GigabitEthernet0/1` et `192.168.2.1/24` sur `GigabitEthernet0/2`. Aucune route statique n'est requise : les trois réseaux sont directement connectés. Sauvegardez avec `copy running-config startup-config`.
5. Sur R3, configurez `10.0.23.2/30` sur `GigabitEthernet0/0` et `192.168.3.1/24` sur `GigabitEthernet0/1`, puis ajoutez les routes réciproques :

```cisco
R3(config)# ip route 192.168.1.0 255.255.255.0 10.0.23.1
R3(config)# ip route 192.168.2.0 255.255.255.0 10.0.23.1
R3(config)# ip route 10.0.12.0 255.255.255.252 10.0.23.1
R3(config)# end
R3# copy running-config startup-config
```

### Étape 4 — Configuration des PC

6. PC1 : `192.168.1.10`, masque `255.255.255.0`, passerelle `192.168.1.1` ; PC2 : `192.168.2.10`, passerelle `192.168.2.1` ; PC3 : `192.168.3.10`, passerelle `192.168.3.1` (masque identique pour les trois).

### Étape 5 — Vérifications IOS

7. Sur chaque routeur, exécutez les commandes de synthèse :

```cisco
R1# show ip interface brief
R1# show ip interface gigabitEthernet 0/0
R1# show ip route
```

8. Vérifiez le masque `255.255.255.252`, l'état `up/up` des interfaces et les codes `C` (connecté) et `S` (statique) dans la table de routage.

### Étape 6 — Tests de connectivité

9. Depuis R1 : `ping 10.0.12.2`, `ping 10.0.23.1` et `ping 192.168.3.10`. Depuis PC1 : `ping 192.168.2.10` puis `ping 192.168.3.10`. Depuis PC3 : `ping 192.168.1.10`.

## Résultats attendus

| Commande | Résultat attendu |
|---|---|
| `show ip interface brief` sur R2 | Trois interfaces `up/up` avec les adresses du plan |
| `show ip interface gigabitEthernet 0/0` sur R1 | Masque `255.255.255.252`, broadcast `10.0.12.3` |
| `show ip route` sur R1 | 2 routes `C` et 3 routes `S` via `10.0.12.2` |
| `ping 192.168.3.10` depuis PC1 | 5 réponses, 0 % de perte |

⚠️ Si le `ping` échoue, vérifiez dans l'ordre : état `up/up` des interfaces, masque `/30` sur les liens, passerelle des PC, puis routes statiques sur R1 et R3.

Comme livrable, présentez les cinq réseaux (réseau, masque, broadcast, première et dernière adresse d'hôte) et les sorties `show ip interface brief` et `show ip route` des trois routeurs.
