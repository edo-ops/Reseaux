# 01. Fonctionnement détaillé — modèles, encapsulation et CLI IOS

## 1. Parcours d'une requête `ping` dans la topologie PC1—SW1—R1—PC2

1. PC1 compare son adresse IP et celle de PC2 à l'aide de son masque : PC2 est sur un autre réseau.
2. PC1 construit une requête **ICMP Echo Request** (type 8), la place dans un segment, puis dans un paquet IP dont l'adresse source est 192.168.10.10 et la destination 192.168.20.10.
3. Comme la destination est distante, la trame Ethernet est adressée à la passerelle par défaut : l'adresse MAC de `GigabitEthernet0/0` de R1.
4. SW1 apprend l'adresse MAC de PC1 sur son port `FastEthernet0/1` et transmet la trame vers le port où se trouve la passerelle.
5. R1 désencapsule la trame, lit l'adresse IP destination, consulte sa table de routage, puis encapsule à nouveau le paquet dans une trame vers PC2 sur `GigabitEthernet0/1`.
6. PC2 répond avec un **ICMP Echo Reply** (type 0) ; le chemin inverse est suivi.

⚠️ Le routeur ne transmet jamais la trame d'origine : il reconstruit une nouvelle trame sur chaque interface sortante. L'adresse MAC change à chaque saut, l'adresse IP source et destination reste stable.

## 2. Premières commandes sur un routeur

```cisco
Router> enable
Router# show version
Router# configure terminal
Router(config)# hostname R1
R1(config)# no ip domain-lookup
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface gigabitEthernet 0/1
R1(config-if)# ip address 192.168.20.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
R1# copy running-config startup-config
```

La commande `no shutdown` passe l'interface de l'état `administratively down` à `up`. Sans elle, l'interface reste désactivée malgré l'adresse IP configurée. Les vérifications se font avec `show ip interface brief`, `show running-config interface gigabitEthernet 0/0` et `show interfaces gigabitEthernet 0/0`.

⚠️ Sur un routeur 1941, les interfaces sont nommées `GigabitEthernet0/0` et `GigabitEthernet0/1` ; sur un switch 2960, on utilise `FastEthernet0/1`, `FastEthernet0/2`, etc.

## 3. Configuration minimale d'un switch de niveau 2

```cisco
Switch> enable
Switch# configure terminal
Switch(config)# hostname SW1
Switch(config)# interface vlan 1
Switch(config-if)# ip address 192.168.10.2 255.255.255.0
Switch(config-if)# no shutdown
Switch(config-if)# exit
Switch(config)# ip default-gateway 192.168.10.1
Switch(config)# end
SW1# copy running-config startup-config
```

L'interface `Vlan1` est l'interface de gestion du switch : elle permet de l'atteindre en IP, mais elle n'intervient pas dans la commutation des trames entre `FastEthernet0/1` et `FastEthernet0/2` si les ports sont dans le VLAN 1 par défaut.

## 4. Configuration IP des hôtes dans Packet Tracer

Dans Packet Tracer, les PC se configurent via **Desktop → IP Configuration** : adresse IPv4, masque `255.255.255.0` et passerelle par défaut. L'équivalent logique en syntaxe IOS (utilisé ici comme référence pédagogique) serait :

```cisco
! PC1 : équivalent IOS de la configuration réseau de l'hôte
PC1(config)# interface fastEthernet 0
PC1(config-if)# ip address 192.168.10.10 255.255.255.0
PC1(config-if)# no shutdown
PC1(config)# ip default-gateway 192.168.10.1
```

## 5. Vérification et interprétation

| Commande IOS | Information attendue | Signe d'anomalie |
|---|---|---|
| `show version` | Modèle, version IOS, mémoire, uptime | `System returned to ROM by power-on` après chaque incident |
| `show ip interface brief` | Adresse IP et état `up/up` ou `down/down` | `administratively down` : interface éteinte |
| `show running-config` | Configuration active complète | Adresse ou passerelle absente |
| `ping 192.168.20.10` | `!!!!` : successeur, `....` : échec | Passerelle ou masque erroné |

⚠️ Un `ping` réussi ne valide pas la couche application. Il confirme seulement que la couche réseau répond entre les deux hôtes.

## 6. Mode Simulation de Packet Tracer

Le mode Simulation permet de cliquer sur une PDU et d'ouvrir l'onglet **OSI Model** : on y voit l'en-tête ajouté ou retiré à chaque couche, l'adresse MAC de la trame et l'adresse IP du paquet. C'est l'outil idéal pour vérifier visuellement l'encapsulation décrite plus haut.
