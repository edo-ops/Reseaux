# Corrigés détaillés — Routage inter-VLAN

Retour aux [exercices](questions.md).

## Corrigé 1 — Rôle de la passerelle

1. Les adresses 192.168.10.10 et 192.168.20.10 appartiennent à deux sous-réseaux /24 différents. PC1 détermine que la destination est hors réseau local : il doit remettre le paquet à sa passerelle par défaut, seul équipement habilité à acheminer vers un autre VLAN.
2. PC1 utilise **192.168.10.1**, l'adresse de `G0/0.10` de R1, c'est-à-dire la passerelle de son propre VLAN.
3. La table ARP contient l'adresse MAC de la passerelle 192.168.10.1. APC1 n'apprend pas directement la MAC de PC2 : les trames sortant du VLAN 10 sont adressées au routeur.

```cisco
C:\> arp -a
```

## Corrigé 2 — Sous-interfaces

1. Activez l'interface physique et précisez qu'elle n'a pas d'adresse IP :

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# no ip address
R1(config-if)# no shutdown
R1(config-if)# exit
```

2. Une seule adresse IP par interface physique suffirait à créer une route connectée, mais il faut **une adresse par VLAN** : les sous-interfaces permettent d'associer chaque adresse à un VID distinct. L'interface physique ne fait que recevoir et émettre les trames taguées.
3. Configuration de la sous-interface puis vérification :

```cisco
R1(config)# interface GigabitEthernet0/0.30
R1(config-subif)# encapsulation dot1q 30
R1(config-subif)# ip address 192.168.30.1 255.255.255.0
R1(config-subif)# end
R1# show ip interface brief
R1# show ip route
R1# show vlans
```

`show ip route` doit afficher `C 192.168.30.0/24 is directly connected, GigabitEthernet0/0.30`.

## Corrigé 3 — SVI sur commutateur Layer 3

1. La commande globale est `ip routing`. Sans elle, le commutateur reste purement Layer 2 et aucune route n'est installée.
2. Configuration :

```cisco
SW1(config)# ip routing
SW1(config)# interface Vlan10
SW1(config-if)# ip address 192.168.10.1 255.255.255.0
SW1(config-if)# no shutdown
SW1(config-if)# exit
SW1(config)# interface Vlan20
SW1(config-if)# ip address 192.168.20.1 255.255.255.0
SW1(config-if)# no shutdown
SW1(config-if)# end
```

3. Une SVI est `down/down` si le VLAN n'existe pas ou si toutes ses interfaces sont éteintes. Elle est `up/down` si le VLAN existe mais qu'aucun port d'accès n'est opérationnel dans ce VLAN (ou si le trunk concerné est down). `show ip interface brief` et `show vlan brief` permettent de distinguer les deux cas.

## Corrigé 4 — Incohérence de trunk

1. Le routeur peut recevoir des trames taguées VID 20, mais aucun port de SW2 ne peut les accueillir : le VLAN 20 n'existe pas localement. IOS maintient donc la sous-interface `up/down` : la couche physique est active, mais la couche logique n'a pas de VLAN correspondant opérationnel.
2. La trame taguée VID 20 arrive jusqu'à SW2 via le trunk SW1-SW2, puis est **abandonnée** sur SW2 : aucun port d'accès n'appartient au VLAN 20, donc PC4 ne reçoit jamais la trame.
3. Correction et vérification :

```cisco
SW2(config)# vlan 20
SW2(config-vlan)# name Technique
SW2(config-vlan)# end
SW2# show vlan brief
SW2# show interfaces trunk
```

Après création, configurez le port de PC4 avec `switchport access vlan 20`. La sous-interface `G0/0.20` passe `up/up` et le ping PC1 vers PC4 aboutit.

## Corrigé 5 — Comparaison des solutions

| Critère | Router-on-a-stick | SVI Layer 3 |
|---|---|---|
| Équipement | Routeur externe + commutateur Layer 2 | Commutateur Layer 3 unique |
| Liens physiques | Un trunk vers le routeur | Aucun lien externe |
| Performances | Limitées au débit du trunk et au CPU du routeur | Routage matériel, latence faible |
| Évolutivité | Ajout de sous-interfaces, mais goulet d'étranglement | Ajout simple de SVI, évolutivité interne |

Cas d'usage :

- **Router-on-a-stick** : petit site, peu de VLAN, commutateur Layer 2 déjà en place et budget limité (TP 01 du chapitre).
- **SVI Layer 3** : campus ou salle serveur avec trafic inter-VLAN important, où le routage doit rester local au commutateur de distribution.

⚠️ Dans les deux cas, la passerelle des postes doit correspondre à l'adresse configurée sur le VLAN local, sinon le trafic ne franchit jamais le domaine de diffusion.
