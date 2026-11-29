# TP-01 — Agréger deux liens LACP entre SW1 et SW2

## Objectif

Créer un EtherChannel LACP de deux membres entre SW1 et SW2, transporter les VLAN 10 et 99 sur le canal, puis couper un membre et vérifier la continuité du trafic entre les deux PC.

## Matériel Packet Tracer

| Équipement | Quantité | Rôle |
|---|---|---|
| Switch 2960 (Cisco IOS) | 2 | SW1 et SW2 |
| PC-PT | 2 | PC1 et PC2 en VLAN 10 |
| Câble cuivre droit | 4 | 2 liens SW1—SW2 et 2 accès PC |
| Câble de console | 1 | Configuration initiale |

## Étapes

1. Ouvrir Packet Tracer et placer SW1, SW2, PC1 et PC2.
2. Câbler `Fa0/1` de SW1 vers `Fa0/1` de SW2, puis `Fa0/2` de SW1 vers `Fa0/2` de SW2.
3. Câbler PC1 sur `Fa0/10` de SW1 et PC2 sur `Fa0/10` de SW2.
4. Sur chaque switch, créer les VLAN 10 (Utilisateurs) et 99 (Gestion) :

```cisco
SW1(config)# vlan 10
SW1(config)# vlan 99
SW1(config)# exit
```

5. Placer les ports des PC dans le VLAN 10 :
```cisco
SW1(config)# interface FastEthernet0/10
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# no shutdown
```

6. Former le canal LACP sur les deux switches (commande identique) :

```cisco
SW1(config)# interface range FastEthernet0/1 - 2
SW1(config-if-range)# channel-group 1 mode active
SW1(config-if-range)# no shutdown
SW2(config)# interface range FastEthernet0/1 - 2
SW2(config-if-range)# channel-group 1 mode active
SW2(config-if-range)# no shutdown
```

7. Configurer le trunk sur l'interface logique uniquement :

```cisco
SW1(config)# interface Port-channel 1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk native vlan 99
SW1(config-if)# switchport trunk allowed vlan 10,99
SW2(config)# interface Port-channel 1
SW2(config-if)# switchport mode trunk
SW2(config-if)# switchport trunk native vlan 99
SW2(config-if)# switchport trunk allowed vlan 10,99
```

8. Attribuer les SVI conformément au plan d'adressage :

```cisco
SW1(config)# interface Vlan10
SW1(config-if)# ip address 192.168.10.1 255.255.255.0
SW1(config)# interface Vlan99
SW1(config-if)# ip address 192.168.99.11 255.255.255.0
SW2(config)# interface Vlan10
SW2(config-if)# ip address 192.168.10.2 255.255.255.0
SW2(config)# interface Vlan99
SW2(config-if)# ip address 192.168.99.12 255.255.255.0
```

9. Vérifier le canal :

```cisco
SW1# show etherchannel summary
SW1# show interfaces port-channel 1
```

10. Configurer PC1 en `192.168.10.11 /24` et PC2 en `192.168.10.12 /24`, puis lancer un ping prolongé de PC1 vers PC2 en mode Simulation pour observer les trames sur les deux câbles.
11. Couper un membre pendant le ping, le rallumer, puis revérifier :
```cisco
SW1(config)# interface FastEthernet0/2
SW1(config-if)# shutdown
SW1(config-if)# no shutdown
SW1# show etherchannel summary
```

## Vérifications attendues

- `show etherchannel summary` affiche `Po1(SU)` et les deux membres `(P)`.
- `show interfaces port-channel 1` indique `up/up` avec des compteurs qui augmentent.
- Le ping PC1 vers PC2 réussit sans perte avant, pendant et après la coupure de `Fa0/2`.
- Après la coupure, un seul membre reste `(P)` et `Po1(SU)` reste inchangé.
- Au retour du câble, les deux membres réintègrent le canal.

## Conclusion

La coupure d'un membre réduit la bande passante disponible, mais ne modifie ni la topologie vue par STP ni la connectivité des hôtes. Un membre `suspended` ou un canal absent se dépanne en alignant la configuration sur `Port-channel 1` et en vérifiant le mode `channel-group 1 mode active` des deux côtés.
