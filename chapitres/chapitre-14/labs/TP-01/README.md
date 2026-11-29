# TP-01 : adjacence OSPF en area 0

## Objectif

Établir une adjacency OSPF complète entre trois routeurs de l'area 0, observer l'élection du DR/BDR sur les segments Ethernet, vérifier la LSDB et obtenir une connectivité entre les deux LAN.

## Matériel Packet Tracer

- 3 routeurs Cisco 2911 (deux interfaces GigabitEthernet suffisent).
- 2 switchs Cisco 2960 et 2 PC.
- Câbles straight-through pour les LAN et les liens routeur-routeur.
- Références : [topologie](topology.md), [adressage](addressing.md), [configurations](configurations/running-config.txt).

![Topologie du lab — vue d'ensemble](topology.png)

*Schéma Mermaid détaillé : [topology.md](topology.md).*

## Étapes

1. **Câbler la topologie.** Relier R1 G0/1 à R2 G0/0, R2 G0/1 à R3 G0/0. Relier les PC aux switchs puis les switchs aux interfaces LAN des routeurs.
2. **Configurer les interfaces.** Sur R1 :

   ```cisco
   R1(config)# interface gigabitEthernet 0/0
   R1(config-if)# ip address 192.168.10.1 255.255.255.0
   R1(config-if)# no shutdown
   R1(config-if)# exit
   R1(config)# interface gigabitEthernet 0/1
   R1(config-if)# ip address 10.0.12.1 255.255.255.252
   R1(config-if)# no shutdown
   ```

3. **Configurer les PC.** PC1 : 192.168.10.10/24, passerelle 192.168.10.1. PC3 : 192.168.30.10/24, passerelle 192.168.30.1.
4. **Créer le loopback de R2** avec `interface loopback 0` et `ip address 2.2.2.2 255.255.255.255`.
5. **Activer OSPF sur R1** :

   ```cisco
   R1(config)# router ospf 1
   R1(config-router)# router-id 1.1.1.1
   R1(config-router)# network 10.0.12.0 0.0.0.3 area 0
   R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
   R1(config-router)# passive-interface gigabitEthernet 0/0
   ```

6. **Activer OSPF sur R2 et R3** de la même manière avec leurs router-id (2.2.2.2 et 3.3.3.3), en annonçant chaque interface dans `area 0`. Sur R2, ajouter `network 2.2.2.2 0.0.0.0 area 0`.
7. **Fixer les priorités DR/BDR** :

   ```cisco
   R1(config-if)# interface gigabitEthernet 0/1
   R1(config-if)# ip ospf priority 10
   R2(config)# interface gigabitEthernet 0/0
   R2(config-if)# ip ospf priority 5
   R2(config-if)# exit
   R2(config)# interface gigabitEthernet 0/1
   R2(config-if)# ip ospf priority 10
   R3(config)# interface gigabitEthernet 0/0
   R3(config-if)# ip ospf priority 5
   ```

8. **Observer l'adjacence.** Après 40 secondes, saisir :

   ```cisco
   R1# show ip ospf neighbor
   R2# show ip ospf interface gigabitEthernet 0/0
   R2# show ip ospf neighbor detail
   ```

9. **Vérifier la LSDB et les routes** :

   ```cisco
   R1# show ip ospf database
   R1# show ip route ospf
   R1# show ip protocols
   R1# ping 192.168.30.10
   ```

10. **Test de stabilité.** Couper le lien R2-R3, observer la disparition du voisin et le recalcul, puis rétablir le câble et vérifier le retour en `FULL`.

## Vérifications et résultats attendus

| Commande | Résultat attendu |
| --- | --- |
| `show ip ospf neighbor` sur R1 | Un voisin 2.2.2.2 en `FULL/DR` via G0/1 |
| `show ip ospf neighbor` sur R2 | Deux voisins : 1.1.1.1 en `FULL/BDR` et 3.3.3.3 en `FULL/BDR` |
| `show ip ospf interface` | Hello 10 s, Dead 40 s, DR et BDR conformes aux priorités |
| `show ip ospf database` | LSA type 1 pour 1.1.1.1, 2.2.2.2 et 3.3.3.3, LSA type 2 pour chaque segment |
| `show ip route ospf` | Routes `O` vers 192.168.30.0/24 et 2.2.2.2/32 avec AD 110 |
| `ping` de PC1 vers PC3 | 4 réponses sur 4 |

⚠️ Packet Tracer affiche parfois des sorties `show ip ospf database` abrégées : s'appuyer sur `show ip ospf neighbor` et `show ip route` pour valider le TP.

## Conclusion

L'identité stable des routeurs, l'appartenance des interfaces à l'area 0 et la cohérence des masques conditionnent l'adjacence. Le DR et le BDR réduisent le nombre d'adjacences sur les segments broadcast sans modifier le résultat du calcul SPF.
