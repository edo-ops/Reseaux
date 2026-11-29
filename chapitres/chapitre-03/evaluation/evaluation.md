# 03. Évaluation du chapitre

## Questions courtes et QCM (10 points, 1 point par réponse)

1. Combien de bits contient une adresse IPv4 ? a) 32 b) 48 c) 64 d) 128
2. Quel masque correspond à un `/30` ? a) 255.255.255.0 b) 255.255.255.128 c) 255.255.255.252 d) 255.255.255.254
3. Combien d'hôtes utilisables offre un `/27` ? a) 30 b) 32 c) 62 d) 64
4. Quelle plage appartient à la RFC 1918 ? a) 8.8.8.0/24 b) 172.16.0.0/12 c) 200.1.1.0/24 d) 224.0.0.0/4
5. Quel est le broadcast du réseau `10.0.12.0/30` ? a) 10.0.12.1 b) 10.0.12.2 c) 10.0.12.3 d) 10.0.12.255
6. Quelle commande configure l'adresse `192.168.1.1` avec un masque /24 sur une interface IOS ? a) `ip address 192.168.1.1 /24` b) `ip address 192.168.1.1 255.255.255.0` c) `ip interface 192.168.1.1 24` d) `address ip 192.168.1.1 255.255.0.0`
7. Quel code caractérise une route directement connectée dans `show ip route` ? a) `S` b) `C` c) `R` d) `O`
8. Quel est l'adresse réseau de `192.168.1.130/26` ? a) 192.168.1.0 b) 192.168.1.64 c) 192.168.1.128 d) 192.168.1.192
9. Vrai ou faux : le VLSM autorise des masques différents dans un même bloc d'adresses.
10. Quelle commande affiche le masque d'une interface en détail ? a) `show ip interface brief` b) `show ip interface` c) `show arp` d) `show version`

## Corrigé commenté

1. **a** : 32 bits, écrits en quatre octets décimaux.
2. **c** : `255.255.255.252` = `/30`, 4 adresses dont 2 utilisables.
3. **a** : 2^5 = 32 adresses moins 2, soit 30 hôtes.
4. **b** : `172.16.0.0/12` est l'une des trois plages privées RFC 1918.
5. **c** : les deux hôtes sont `.1` et `.2`, le broadcast est `.3`.
6. **b** : IOS exige le masque en décimal pointé, pas la notation `/n` dans `ip address`.
7. **b** : `C` signifie *connected* ; `S` désigne une route statique.
8. **c** : 130 ET 192 donne 128 dans le dernier octet.
9. **Vrai** : le VLSM découpe un bloc avec des préfixes de longueurs variables, sans chevauchement.
10. **b** : `show ip interface` détaille le masque et les propriétés ; `show ip interface brief` donne une vue synthétique.

## Grille d'évaluation sur 20

| Critère | Points | Attendu |
|---|---|---|
| Questions courtes et QCM | 10 | 10 bonnes réponses |
| Topologie et modèles d'équipements | 3 | 1941, 2911 pour R2, 3 PC, 5 liaisons |
| Plan d'adressage VLSM | 3 | /24 pour les LAN, /30 pour les liens, aucun chevauchement |
| Configuration et vérification IOS | 2 | `ip address`, `no shutdown`, `show ip interface`, routes |
| Compte rendu | 2 | Plages, broadcasts et next-hop corrects |

## Scénario de dépannage (5 points bonus)

**Symptôme** : PC1 (`192.168.1.10/24`) ne joint pas PC3 (`192.168.3.10/24`). Le `ping` de R1 vers `10.0.23.1` réussit, mais celui vers `192.168.3.10` affiche `.....`. `show ip interface brief` indique toutes les interfaces `up/up`.

**Cause probable** : la route statique vers `192.168.3.0/24` est absente ou pointe vers un next-hop erroné sur R1. Le paquet s'arrête donc à R1, qui ne sait pas où envoyer le trafic destiné au LAN 3.

**Commande de diagnostic** :

```cisco
R1# show ip route
R1# show ip route static
R1# show running-config | include ip route
```

La table de routage ne contient pas d'entrée `S 192.168.3.0/24` ou celle-ci indique un next-hop qui n'existe pas.

**Correction** :

```cisco
R1# configure terminal
R1(config)# ip route 192.168.3.0 255.255.255.0 10.0.12.2
R1(config)# end
R1# show ip route static
R1# ping 192.168.3.10
```

Le next-hop `10.0.12.2` correspond à `GigabitEthernet0/0` de R2. Après correction, les `ping` depuis PC1 vers PC3 doivent réussir à 100 %.
