# TP-01 : ABR, résumé et redistribution

## Objectif

Configurer R2 comme ABR entre l'area 0 et l'area 10, récapituler deux réseaux de l'area 10, redistribuer une route statique dans OSPF et diffuser une route par défaut. Observer les codes `O IA`, `O E2` et `O*E2`.

## Matériel Packet Tracer

- 3 routeurs Cisco 2911, 2 switchs 2960 et 2 PC.
- Câbles straight-through entre routeurs et vers les switchs.
- Packet Tracer version 7.3 ou supérieure recommandée (support multi-zones partiel).
- Références : [topologie](topology.md), [adressage](addressing.md), [configurations](configurations/running-config.txt).

## Étapes

1. **Câbler et adresser.** R1 G0/1 vers R2 G0/0 (10.0.12.0/30) ; R2 G0/1 vers R3 G0/0 (10.0.23.0/30). Configurer les interfaces et les PC selon le plan d'adressage.
2. **Créer les loopbacks.** R2 Loopback0 : 2.2.2.2/32 (area 0). R3 Loopback0 : 192.168.31.1/24 (area 10).
3. **Configurer l'area 0 sur R1** :

   ```cisco
   R1(config)# router ospf 1
   R1(config-router)# router-id 1.1.1.1
   R1(config-router)# network 10.0.12.0 0.0.0.3 area 0
   R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
   R1(config-router)# passive-interface gigabitEthernet 0/0
   ```

4. **Configurer l'ABR R2** avec une interface dans chaque zone et le loopback dans le backbone :

   ```cisco
   R2(config-router)# network 10.0.12.0 0.0.0.3 area 0
   R2(config-router)# network 2.2.2.2 0.0.0.0 area 0
   R2(config-router)# network 10.0.23.0 0.0.0.3 area 10
   ```

5. **Configurer l'area 10 sur R3** avec les réseaux 10.0.23.0/30, 192.168.30.0/24 et 192.168.31.0/24.
6. **Vérifier l'adjacence** sur les trois routeurs avant toute redistribution :

   ```cisco
   R1# show ip ospf neighbor
   R2# show ip ospf neighbor
   R2# show ip ospf interface gigabitEthernet 0/1
   ```

7. **Récapituler l'area 10 sur l'ABR :**

   ```cisco
   R2(config-router)# area 10 range 192.168.30.0 255.255.254.0
   ```

8. **Ajouter la statique et la redistribuer sur R2 :**

   ```cisco
   R2(config)# ip route 172.16.99.0 255.255.255.0 10.0.23.1
   R2(config)# router ospf 1
   R2(config-router)# redistribute static subnets
   ```

9. **Diffuser une route par défaut depuis R2 :**

   ```cisco
   R2(config)# ip route 0.0.0.0 0.0.0.0 10.0.12.1
   R2(config-router)# default-information originate
   ```

10. **Vérifier les routes et la connectivité :**

    ```cisco
    R1# show ip route ospf
    R3# show ip route ospf
    R1# show ip ospf database summary
    R1# show ip ospf database external
    R1# ping 192.168.30.10
    ```

11. **Observer les limites de Packet Tracer.** Sur R1, saisir `show ip ospf border-routers`. Si la commande est refusée ou si le résumé /23 n'apparaît pas dans `show ip route`, noter l'écart et utiliser `show ip route` et `show ip ospf database` comme preuve de repli.

## Vérifications et résultats attendus

| Commande | Résultat attendu |
| --- | --- |
| `show ip ospf neighbor` sur R2 | Deux voisins en `FULL` : 1.1.1.1 en area 0 et 3.3.3.3 en area 10 |
| `show ip route` sur R1 | Route `O IA` vers 192.168.30.0/23 via 10.0.12.2 |
| `show ip route` sur R3 | Routes `O IA` vers 192.168.10.0/24 et 2.2.2.2/32 |
| `show ip route` sur R3 | Route `O E2` vers 172.16.99.0/24 et route `O*E2` par défaut |
| `show ip ospf database summary` | LSA type 3 générées par l'ABR 2.2.2.2 |
| `ping` de PC1 vers PC3 | 4 réponses sur 4 |

## Limitations Packet Tracer à documenter

- `area range` peut être accepté sans que la table de R1 affiche le /23 : la récapitulation n'est pas simulée fidèlement.
- `show ip ospf border-routers` est souvent indisponible ; s'appuyer sur `show ip route` et `show ip ospf database summary`.
- `show ip ospf database external` peut être vide malgré la présence de `O E2` dans la table.
- `default-information originate` peut nécessiter l'option `always` selon la version.
- Aucune virtual link n'est supportée : l'area 10 doit rester physiquement connectée à l'area 0 via R2.

⚠️ Ces écarts sont ceux du simulateur, pas de Cisco IOS. Un compte rendu doit distinguer ce qui est vérifié dans Packet Tracer de ce qui est attendu sur un routeur réel.
