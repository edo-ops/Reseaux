# Routage inter-VLAN — concepts

## 1. Pourquoi un équipement de couche 3 ?

Un VLAN est un domaine de diffusion de couche 2 : les trames ne franchissent pas ses limites. Pour qu'un PC du VLAN 10 atteigne un PC du VLAN 20, il faut un **routeur** ou un **commutateur Layer 3**. L'équipement de couche 3 possède une adresse dans chaque VLAN : c'est la **passerelle par défaut** des postes.

| Sans routeur | Avec routage inter-VLAN |
|---|---|
| Ping intra-VLAN possible | Ping intra-VLAN possible |
| Ping inter-VLAN impossible | Ping inter-VLAN possible |
| ARP limité au VLAN local | ARP répondu par la passerelle du VLAN local |

⚠️ Le PC ne sait pas qu'il change de VLAN : il envoie simplement sa trame à l'adresse MAC de sa passerelle.

## 2. Router-on-a-stick

Le **router-on-a-stick** utilise une seule interface physique reliée par un trunk au commutateur. Des **sous-interfaces** logiques, une par VLAN, portent chacune une adresse IP et une encapsulation 802.1Q.

| Élément | Rôle |
|---|---|
| Interface physique `G0/0` | Port trunk, **aucune adresse IP**, seulement `no shutdown` |
| Sous-interface `G0/0.10` | Passerelle du VLAN 10, `encapsulation dot1q 10` |
| Sous-interface `G0/0.20` | Passerelle du VLAN 20, `encapsulation dot1q 20` |
| Sous-interface native | `encapsulation dot1q <vid> native` pour les trames non taguées |

Le numéro après le point est un identifiant local de sous-interface ; il est pratique de le faire correspondre au VID, mais IOS ne l'impose pas.

| Avantage | Limite |
|---|---|
| Une seule liaison physique vers le commutateur | Tout le trafic inter-VLAN partage la bande passante du lien |
| Compatible avec les commutateurs Layer 2 | Point de défaillance unique |
| Configuration simple et lisible | Latence supplémentaire due à l'aller-retour vers le routeur |

⚠️ Une sous-interface passe `up/up` seulement si l'interface physique est active, si le trunk est actif et si le VLAN correspondant existe et est autorisé sur le trunk.

## 3. SVI sur commutateur Layer 3

Un commutateur Layer 3 (3560, 3650, 3750, 9300) peut router sans routeur externe. On crée une **SVI** (Switched Virtual Interface) par VLAN, puis on active le routage avec `ip routing`.

```cisco
SW1(config)# ip routing
SW1(config)# interface Vlan10
SW1(config-if)# ip address 192.168.10.1 255.255.255.0
SW1(config-if)# no shutdown
```

| Caractéristique | Router-on-a-stick | SVI Layer 3 |
|---|---|---|
| Routage effectué par | Routeur externe | Commutateur Layer 3 |
| Lien vers le commutateur | Trunk obligatoire | Interne au commutateur |
| Performances | Limitées par le lien trunk | Routage matériel, plus rapide |
| Commande d'activation | Aucune sur le routeur | `ip routing` indispensable |

## 4. Table de routage et voisins

Le routage inter-VLAN crée des routes **connectées** (`C`) vers les réseaux des VLAN. `show ip route` affiche ces routes ; `show vlans` sur le routeur associe chaque sous-interface à son VLAN et compte les trames.

| Commande | Attendu |
|---|---|
| `show ip route` | Routes `C 192.168.10.0/24` et `C 192.168.20.0/24` |
| `show ip interface brief` | Sous-interfaces `up/up` |
| `show vlans` | VID, interface physique et sous-interface associée |
| `show arp` | Passerelle du VLAN et postes distants appris |

## 5. Points clés à retenir

- Un VLAN isolé en couche 2 nécessite une passerelle de couche 3 pour en sortir.
- En router-on-a-stick, l'interface physique n'a **jamais** d'adresse IP.
- Chaque sous-interface porte une encapsulation `dot1q` avec son VID.
- Sur un commutateur Layer 3, `ip routing` doit être activé explicitement.
- Une passerelle mal définie sur le PC suffit à bloquer tout le trafic inter-VLAN.
