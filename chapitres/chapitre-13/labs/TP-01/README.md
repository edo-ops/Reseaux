# TP-01 : comparer RIP et EIGRP

## Objectif

Configurer successivement RIP version 2 puis EIGRP sur trois routeurs en chaîne, vérifier les tables de routage, puis observer la convergence après la coupure du lien R2-R3.

## Matériel Packet Tracer

- 3 routeurs Cisco 2911 avec module HWIC-2T (ports Serial0/0/0 et Serial0/0/1).
- 3 PC, 3 switchs Cisco 2960 (un par LAN).
- Câbles straight-through pour les LAN, câbles série DCE entre routeurs.
- Fichier de référence : [topologie](topology.md) et [adressage](addressing.md).

## Étapes

1. **Monter la topologie.** Relier R1 à R2 par `Serial0/0/0`, R2 à R3 par `Serial0/0/1`. Vérifier que le connecteur DCE est du côté de R1 sur le premier lien et de R2 sur le second.
2. **Configurer les interfaces.** Sur chaque routeur, entrer `configure terminal`, puis par exemple sur R1 :

   ```cisco
   R1(config)# interface gigabitEthernet 0/0
   R1(config-if)# ip address 192.168.10.1 255.255.255.0
   R1(config-if)# no shutdown
   R1(config-if)# exit
   R1(config)# interface serial 0/0/0
   R1(config-if)# ip address 10.0.12.1 255.255.255.252
   ```

3. **Régler l'horloge** sur les extrémités DCE uniquement :

   ```cisco
   R2(config-if)# clock rate 64000
   R2(config-if)# no shutdown
   ```

   ⚠️ Le masque des liaisons série est `255.255.255.252` (/30) ; le clock rate n'est saisi que du côté DCE du câble.

4. **Configurer les PC.** Attribuer 192.168.10.10, 192.168.20.10 et 192.168.30.10 avec le masque 255.255.255.0 et la passerelle du routeur du LAN.
5. **Activer RIP v2 sur les trois routeurs** avec `router rip`, `version 2`, `no auto-summary` et les trois commandes `network` ; ajouter `passive-interface gigabitEthernet 0/0`.
6. **Vérifier RIP** après 40 secondes :

   ```cisco
   R1# show ip protocols
   R1# show ip rip database
   R1# show ip route rip
   R1# ping 192.168.30.10
   ```

7. **Basculer vers EIGRP** : `no router rip` sur les trois routeurs, puis `router eigrp 100` avec les réseaux en wildcard et `no auto-summary`.
8. **Vérifier EIGRP** :

   ```cisco
   R2# show ip eigrp neighbors
   R2# show ip eigrp topology
   R2# show ip route eigrp
   ```

9. **Test de convergence.** Depuis PC1, lancer `ping -t 192.168.30.10`. Supprimer le câble série entre R2 et R3, noter le nombre de réponses perdues avec RIP, rétablir, puis répéter avec EIGRP.

## Vérifications `show` attendues

| Commande | Résultat attendu |
| --- | --- |
| `show ip protocols` | RIP : updates 30 s, AD 120 ; EIGRP : AS 100, K values 1 0 1 0 0 |
| `show ip rip database` | Routes 192.168.20.0/24 à 1 saut et 192.168.30.0/24 à 2 sauts sur R1 |
| `show ip eigrp neighbors` | R2 liste deux voisins, un sur Serial0/0/0 et un sur Serial0/0/1 |
| `show ip eigrp topology` | Entrées préfixées `P`, avec un successeur par réseau distant |
| `show ip route` | Codes `R` puis `D`, AD 120 puis 90 |
| `ping` de PC1 vers PC3 | 4 réponses sur 4 en régime stable |

## Résultats attendus

- En RIP, R1 apprend les deux LAN distants avec des métriques 1 et 2 ; le ping vers PC3 réussit après quelques secondes.
- En EIGRP, les voisins s'établissent en moins de 15 secondes et les routes ont une métrique composée.
- Après coupure du lien R2-R3, RIP met environ 180 s à invalider la route, contre quelques secondes pour EIGRP.
- Le rechargement des configs de référence (voir [running-config](configurations/running-config.txt)) doit reproduire exactement ces résultats.
