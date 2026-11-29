# TP-01 — Routage statique R1—R2—R3

## Objectif

Interconnecter trois LAN par des liens `/30`, installer les routes statiques nécessaires sur R1 et R2, configurer une route par défaut sur R3, puis vérifier la connectivité et le chemin avec `show ip route` et `traceroute`.

## Matériel Packet Tracer

| Équipement | Quantité | Rôle |
|---|---|---|
| Routeur 2911 (Cisco IOS) | 3 | R1, R2, R3 |
| PC-PT | 3 | PC1, PC2, PC3 |
| Switch 2960 | 3 | Un par LAN (facultatif si le routeur a assez de ports) |
| Câble cuivre droit | 6 | 2 liens routeur—routeur et 3 accès PC |
| Câble de console | 1 | Configuration des routeurs |

## Étapes

1. Placer R1, R2, R3 et les trois PC sur l'espace de travail.
2. Câbler `G0/1` de R1 sur `G0/0` de R2, et `G0/1` de R2 sur `G0/0` de R3.
3. Câbler PC1 sur `G0/0` de R1, PC2 sur `G0/2` de R2 et PC3 sur `G0/1` de R3.
4. Configurer les adresses des interfaces selon le plan d'adressage.

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 10.0.12.1 255.255.255.252
R1(config-if)# no shutdown
R2(config)# interface GigabitEthernet0/0
R2(config-if)# ip address 10.0.12.2 255.255.255.252
R2(config-if)# no shutdown
R2(config)# interface GigabitEthernet0/1
R2(config-if)# ip address 10.0.23.1 255.255.255.252
R2(config-if)# no shutdown
R2(config)# interface GigabitEthernet0/2
R2(config-if)# ip address 192.168.20.1 255.255.255.0
R2(config-if)# no shutdown
R3(config)# interface GigabitEthernet0/0
R3(config-if)# ip address 10.0.23.2 255.255.255.252
R3(config-if)# no shutdown
R3(config)# interface GigabitEthernet0/1
R3(config-if)# ip address 192.168.30.1 255.255.255.0
R3(config-if)# no shutdown
```

5. Observer les routes connectées avant d'ajouter quoi que ce soit.

```cisco
R1# show ip route
```

6. Ajouter les routes statiques vers les LAN distants.

```cisco
R1(config)# ip route 192.168.20.0 255.255.255.0 10.0.12.2
R1(config)# ip route 192.168.30.0 255.255.255.0 10.0.12.2
R2(config)# ip route 192.168.10.0 255.255.255.0 10.0.12.1
R2(config)# ip route 192.168.30.0 255.255.255.0 10.0.23.2
R3(config)# ip route 192.168.10.0 255.255.255.0 10.0.23.1
R3(config)# ip route 192.168.20.0 255.255.255.0 10.0.23.1
```

7. Remplacer les deux routes de R3 par une route par défaut.

```cisco
R3(config)# no ip route 192.168.10.0 255.255.255.0 10.0.23.1
R3(config)# no ip route 192.168.20.0 255.255.255.0 10.0.23.1
R3(config)# ip route 0.0.0.0 0.0.0.0 10.0.23.1
```

8. Configurer les PC : PC1 `192.168.10.10/24` passerelle `192.168.10.1`, PC2 `192.168.20.10/24` passerelle `192.168.20.1`, PC3 `192.168.30.10/24` passerelle `192.168.30.1`.
9. Vérifier la table et le chemin.

```cisco
R1# show ip route
R1# show ip route static
R1# show ip route 192.168.30.0
R1# traceroute 192.168.30.10
R3# show ip route 0.0.0.0
R3# show arp
```

10. Lancer les ping PC1 vers PC2, PC1 vers PC3 et PC3 vers PC1.

## Vérifications attendues

- `show ip route` affiche `C` pour les trois réseaux connectés à chaque routeur et `S` pour les LAN distants.
- Sur R3, la route par défaut apparaît sous la forme `S* 0.0.0.0/0 [1/0] via 10.0.23.1`.
- `show ip route 192.168.30.0` sur R1 indique `via 10.0.12.2`.
- `traceroute 192.168.30.10` depuis R1 passe par `10.0.12.2` puis `10.0.23.2`.
- Tous les ping entre PC réussissent ; le premier peut être perdu pendant la résolution ARP.

## Pour aller plus loin

Ajouter sur R1 une route flottante de secours avec `ip route 192.168.30.0 255.255.255.0 10.0.12.2 200`, puis la comparer avec la route active dans `show ip route 192.168.30.0`.
