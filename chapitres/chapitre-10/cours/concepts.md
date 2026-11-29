# Concepts — EtherChannel et agrégation de liens

## 1. Principe général

L'EtherChannel regroupe plusieurs liens Ethernet physiques en **un seul lien logique** appelé `Port-channel`. Pour STP, pour la table de routage et pour les interfaces SVI, il n'existe qu'une interface `Port-channel1`. Les trames sont réparties sur les membres actifs selon une fonction de hachage.

| Bénéfice | Effet observé |
|---|---|
| Bande passante | Addition des débits des membres (2 × 100 Mbit/s ≈ 200 Mbit/s) |
| Redondance | Si un membre tombe, les autres continuent sans recalcul STP |
| STP | Un seul port logique en état de *forwarding* |
| Équilibrage | Répartition par flot, jamais par paquet |

## 2. Les trois méthodes de négociation

| Méthode | Mode IOS | Rôle | Référence |
|---|---|---|---|
| Statique | `on` | Aucun échange, canal imposé | Cisco |
| PAgP | `desirable` | Initie la négociation | Cisco propriétaire |
| PAgP | `auto` | Répond uniquement | Cisco propriétaire |
| LACP | `active` | Initie la négociation | IEEE 802.1AX (802.3ad) |
| LACP | `passive` | Répond uniquement | IEEE 802.1AX (802.3ad) |

| Combinaison | Résultat |
|---|---|
| `active \| active` | Canal LACP opérationnel |
| `active \| passive` | Canal LACP opérationnel |
| `passive \| passive` | Aucun canal : personne ne parle en premier |
| `desirable \| auto` | Canal PAgP opérationnel |
| `auto \| auto` | Aucun canal |
| `on \| on` | Canal statique opérationnel |
| `on \| active` | Incohérent : le canal reste *suspended* |

⚠️ Le mode `on` ne détecte pas une erreur de câblage : STP peut voir une boucle si les deux extrémités ne sont pas correctement couplées. Préférer LACP en production.

## 3. Conditions de cohérence des ports

- Même vitesse et même mode duplex sur tous les membres.
- Même mode de commutation : tous *access* avec le même VLAN, ou tous *trunk*.
- Même liste de VLAN autorisés et même VLAN natif si le canal est un trunk.
- Même MTU et mêmes options de sécurité (port-security, DHCP snooping).
- Membres situés sur le même switch, ou sur les membres d'une même pile.
- Au maximum 8 ports actifs par canal ; LACP peut garder 16 candidats en attente.

⚠️ Appliquer la configuration sur l'interface logique `Port-channel 1` : les membres physiques héritent de ses paramètres. Une différence de configuration place le membre en état `suspended` dans `show etherchannel summary`.

## 4. Ce que fait LACP

LACP échange des PDUs contenant l'identité de l'expéditeur (priorité système + adresse MAC), la priorité du port, son numéro et l'état de la liaison. Le plus petit identifiant système gagne la décision. Les PDUs lents sont envoyés toutes les 30 secondes, les PDUs rapides toutes les 1 seconde.

| Paramètre | Valeur par défaut | Rôle |
|---|---|---|
| Priorité système | 32768 | Élit le switch qui décide des ports actifs |
| Priorité de port | 128 | Élit les ports à retenir si plus de 8 sont disponibles |
| Nombre maximal | 16 candidats | 8 ports actifs et 8 en attente |

## 5. Équilibrage de charge

La commande globale `port-channel load-balance src-dst-ip` choisit la clé de hachage. Les autres clés sont `src-ip`, `dst-ip`, `src-mac`, `dst-mac` et `src-dst-mac`. Le hachage est **par flot** : tous les paquets d'un même dialogue suivent le même membre, ce qui évite la réorganisation des trames. Un flot unique ne peut donc jamais consommer toute la bande du canal.

## 6. Couche 3 et supervision

Une interface `Port-channel` peut porter une adresse IP sur un routeur, ou être le trunk d'un switch de couche 3 avec une SVI. Les routes statiques pointant vers un port-channel ont une distance administrative de 1, exactement comme sur une interface physique.

| Commande | Information obtenue |
|---|---|
| `show etherchannel summary` | État du canal et de chaque membre |
| `show interfaces port-channel 1` | Débit, erreurs et compteurs du lien logique |
| `show etherchannel load-balance` | Algorithme de répartition en cours |
| `show spanning-tree` | Port logique unique vu par STP |

## 7. ⚠️ Erreurs fréquentes

- Deux extrémités en `passive` : aucun PDU n'est initié.
- Vitesses ou VLAN différents : membre `suspended`.
- Paramètres saisis sur les ports physiques puis écrasés lors de l'ajout au canal.
- Oubli de `no shutdown` sur un membre : le canal ne monte qu'avec les ports actifs restants.
