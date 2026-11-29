# VLAN et trunk 802.1Q — concepts

## 1. Domaine de diffusion

Un **domaine de diffusion** regroupe tous les ports vers lesquels une trame de diffusion (adresse MAC `FF:FF:FF:FF:FF:FF`) est relayée. Un commutateur L2 inonde la trame sur tous les ports du domaine, sauf le port d'entrée.

Sans VLAN, tous les ports d'un commutateur appartiennent au même domaine de diffusion : une requête ARP d'un PC est vue par tous les autres PC du commutateur.

| Propriété | Commutateur sans VLAN | Commutateur avec VLAN |
|---|---|---|
| Nombre de domaines de diffusion | Un seul | Un par VLAN |
| Portée d'une broadcast | Tous les ports | Les ports du VLAN seulement |
| Isolation de couche 2 | Absente | Entre VLAN uniquement |
| Travail entre deux groupes | Direct | Routage obligatoire (chapitre 08) |

⚠️ Un domaine de diffusion n'est **pas** un domaine de collision : chaque port de commutateur reste son propre domaine de collision (full-duplex).

## 2. Le VLAN

Un **VLAN** (Virtual Local Area Network) est un réseau logique de couche 2. Il regroupe des ports physiques par fonction, par équipe ou par projet, indépendamment de leur emplacement physique. Les trames d'un VLAN ne peuvent pas atteindre directement un autre VLAN, même si les deux PC sont branchés sur le même commutateur.

| Identifiant | Usage |
|---|---|
| 0 | Réservé (priorité 802.1Q uniquement) |
| 1 | VLAN par défaut, créé automatiquement sur IOS |
| 2 à 4094 | VLAN utilisables |
| 4095 | Réservé |

Le champ VID du tag 802.1Q codant 12 bits, le nombre maximal de VLAN est 4094.

⚠️ Supprimer le VLAN 1 est possible sur certains modèles mais fortement déconseillé : de nombreux protocoles de contrôle (CDP, VTP, STP) l'utilisent par défaut.

## 3. Le tag 802.1Q

La norme **IEEE 802.1Q** insère un identifiant de 4 octets dans l'en-tête Ethernet. Le champ `EtherType` passe de `0x0800` (IPv4) à `0x8100`, ce qui signale la présence du tag.

| Champ | Taille | Rôle |
|---|---|---|
| TPID | 16 bits | Valeur `0x8100`, identifie une trame taguée |
| PCP | 3 bits | Priorité 802.1p pour la QoS (0 à 7) |
| DEI | 1 bit | Indicateur d'éligibilité à la suppression (Drop Eligible Indicator) |
| VID | 12 bits | Numéro de VLAN (1 à 4094) |

Une trame taguée est donc plus longue de 4 octets. Le commutateur qui reçoit la trame sur un trunk lit le VID, puis retire le tag avant de l'envoyer sur un port d'accès : le PC ne voit jamais le tag.

## 4. Port d'accès et port trunk

| Type de port | Comportement | Usage typique |
|---|---|---|
| Access | Une seule VLAN, trames envoyées et reçues **sans tag** | Connexion d'un PC, imprimante, serveur |
| Trunk | Plusieurs VLAN, trames **taguées** (sauf VLAN natif) | Lien entre commutateurs ou vers un routeur |

Sur un trunk, la liste `allowed vlan` limite les VLAN transportés : réduire cette liste diminue la surface de diffusion et évite de propager inutilement des VLAN inutilisés.

⚠️ Un VLAN doit exister sur **les deux** commutateurs pour traverser le trunk. Créer le VLAN 10 sur SW1 seulement rend le ping entre PC1 et PC3 impossible.

## 5. Le VLAN natif

Le **VLAN natif** (VLAN 1 par défaut) circule **sans tag** sur le trunk. Le commutateur de réception attribue les trames non taguées à ce VLAN natif.

| Situation | Conséquence |
|---|---|
| VLAN natif identique aux deux extrémités | Trames non taguées correctement classées |
| VLAN natif différent (mismatch) | Trames classées dans le mauvais VLAN, connectivité perdue |
| Trame reçue non taguée sur un trunk | Classée dans le VLAN natif du port |

⚠️ Pour éviter un « VLAN hopping », la bonne pratique est de réserver un VLAN natif inutilisé (par exemple 99) et de l'exclure de la liste `allowed vlan`. Le TP du chapitre 07 garde le VLAN 1 natif pour rester simple.

## 6. Dynamic Trunking Protocol

DTP peut négocier automatiquement le mode trunk entre deux ports Cisco. En production, on désactive cette négociation avec `switchport nonegotiate` et on force le mode avec `switchport mode trunk` : la configuration est ainsi prévisible.

## 7. Points clés à retenir

- Un VLAN = un domaine de diffusion logique de couche 2.
- Le tag 802.1Q ajoute 4 octets et porte le VID sur 12 bits.
- Un port d'accès ne voit qu'un VLAN et ne tague jamais.
- Un trunk transporte plusieurs VLAN tagués, sauf le VLAN natif.
- Sans routeur ou SVI, aucun ping inter-VLAN n'est possible (voir chapitre 08).
- `show vlan brief` et `show interfaces trunk` sont les deux vérifications essentielles.
