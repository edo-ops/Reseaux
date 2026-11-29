# Concepts — Haute disponibilité HSRP et VRRP

## Le problème : une seule passerelle

Un poste configure une seule adresse de passerelle par défaut. Si ce routeur tombe, les trames destinées au réseau externe partent vers une machine hors service : le VLAN entier est isolé, même si un second routeur est câblé.

Les protocoles de **redondance de premier saut** (FHRP, First Hop Redundancy Protocol) présentent plusieurs routeurs comme une seule passerelle logique.

## Principe de la passerelle virtuelle

| Élément | Définition |
| --- | --- |
| IP virtuelle | Adresse configurée comme passerelle par défaut sur les postes |
| MAC virtuelle | Adresse MAC spéciale associée à l'IP virtuelle, réellement utilisée en trame Ethernet |
| Groupe | Identifiant partagé par les routeurs participants (ici le groupe `10`) |
| Active / Master | Routeur qui répond aux requêtes ARP pour l'IP virtuelle et transmet le trafic |
| Standby / Backup | Routeur prêt à reprendre immédiatement le rôle en cas de défaillance |

Les postes ne voient jamais changer leur configuration : seul le routeur qui porte la MAC virtuelle change. La bascule est transparente pour l'utilisateur après expiration de son cache ARP.

⚠️ L'IP virtuelle **ne doit pas** être l'adresse physique d'une interface, et doit appartenir au même sous-réseau que les postes.

## HSRP : états et rôles

| Rôle | Nom HSRP | Comportement |
| --- | --- | --- |
| Actif | `Active` | Transmet les paquets, envoie les messages `hello`, répond à l'ARP de la VIP |
| Veille | `Standby` | Écoute les `hello`, prêt à devenir actif |
| Écoute | `Listen` | Reçoit les messages, ne participe pas à l'élection |

HSRP Cisco propriétaire fonctionne par défaut en version 1 (adresse multicast `224.0.0.2`, MAC virtuelle `0000.0C07.ACxx`). La version 2 utilise `224.0.0.102` et un espace de groupes plus large.

## Élection et priorité

- Le routeur avec la **priorité la plus élevée** devient actif ; valeur par défaut `100`, plage `0` à `255`.
- En cas d'égalité, c'est l'adresse IP physique la plus haute qui gagne.
- `preempt` autorise un routeur plus prioritaire à reprendre le rôle après être redevenu disponible.
- `track` diminue la priorité si une interface (souvent le lien WAN) tombe, ce qui force la bascule.

⚠️ Sans `preempt`, le routeur redémarré ne reprend pas automatiquement le rôle `Active`, même avec une priorité supérieure. C'est souvent la cause d'une « bascule qui ne revient pas ».

## VRRP en comparaison

| Critère | HSRP | VRRP |
| --- | --- | --- |
| Standard | Cisco propriétaire | RFC 5798, ouvert |
| Rôles | `Active` / `Standby` | `Master` / `Backup` |
| Adresse IP virtuelle | `@ip` du groupe | Adresse du routeur maître (`IP owner`) possible |
| Commande de vérification | `show standby brief` | `show vrrp` |
| Commande de configuration | `standby 10 ip ...` | `vrrp 10 ip ...` |

Le fonctionnement reste identique : messages périodiques, élection par priorité, bascule transparente. VRRP est à privilégier dans un environnement multi-constructeurs.

## GLBP en aperçu

GLBP (Gateway Load Balancing Protocol) ajoute la **répartition de charge** : plusieurs routeurs répondent à l'ARP de la même VIP avec des adresses MAC virtuelles différentes. Le routeur `AVG` (Active Virtual Gateway) distribue les clients entre les `AVF` (Active Virtual Forwarder).

⚠️ GLBP répartit le trafic sortant mais ne remplace pas une politique QoS : le retour peut emprunter un autre chemin. Sa configuration dépasse le cadre de ce chapitre ; retenez seulement son rôle.

## À retenir

- Une VIP et une MAC virtuelle donnent l'illusion d'un routeur unique aux postes.
- Priorité + preempt + track = bascule déterministe.
- HSRP vérifie avec `show standby brief`, VRRP avec `show vrrp`.
- La bascule doit toujours être testée par une panne simulée (`shutdown`).
