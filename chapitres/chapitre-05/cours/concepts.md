# Concepts — Introduction à IPv6 sur Cisco IOS

## 1. Pourquoi IPv6

IPv6 utilise des adresses de **128 bits**, soit 32 hexadécimales réparties en huit groupes de 16 bits séparés par des deux-points. Il remplace IPv4 dont l'espace d'adressage est épuisé et simplifie la configuration automatique des hôtes.

| Caractéristique | IPv4 | IPv6 |
| --- | --- | --- |
| Taille d'adresse | 32 bits | 128 bits |
| Notation | Décimale pointée | Hexadécimale séparée par des deux-points |
| Diffusion | Broadcast utilisé | Multicast et anycast, pas de broadcast |
| Configuration automatique | DHCP principalement | SLAAC et DHCPv6 |
| Voisins | ARP | Neighbor Discovery Protocol |

## 2. Format et compression

Une adresse complète s'écrit `2001:0DB8:0000:0000:0001:0000:0000:0001`. Deux règles de compression sont applicables :

1. Supprimer les zéros en tête de chaque groupe : `2001:DB8:0:0:1:0:0:1`.
2. Remplacer la plus longue suite de groupes nuls par `::`, **une seule fois** dans l'adresse : `2001:db8::1:0:0:1`.

| Forme complète | Forme compressée | Commentaire |
| --- | --- | --- |
| 2001:0DB8:0000:0000:0000:0000:0000:0001 | 2001:db8::1 | Suite de zéros remplacée par `::` |
| FE80:0000:0000:0000:020C:29FF:FE12:3456 | fe80::20c:29ff:fe12:3456 | Link-local dérivée de l'adresse MAC |
| 0000:0000:0000:0000:0000:0000:0000:0001 | ::1 | Boucle locale IPv6 |
| FF02:0000:0000:0000:0000:0000:0000:0001 | ff02::1 | Multicast tous les noeuds du lien |

⚠️ Le préfixe `2001:db8::/32` est réservé aux exemples et aux documentation : il ne doit jamais être routé sur un réseau réel.

## 3. Types d'adresses

| Type | Préfixe ou forme | Portée | Usage |
| --- | --- | --- | --- |
| Unicast global | 2000::/3 | Internet | Adresse publique routable |
| Link-local | fe80::/10 | Lien local | Voisinage et passerelle par défaut |
| Multicast | ff00::/8 | Lien ou domaine | Groupes de destination |
| Anycast | Identique à unicast global | Plus proche noeud | Services redondants |
| Non spécifiée | :: | Aucune | Adresse source initiale |
| Boucle locale | ::1 | Hôte local | Test de la pile IPv6 |

⚠️ Toute interface IPv6 Cisco IOS possède une adresse link-local, même si aucune adresse globale n'est configurée. Elle commence toujours par `fe80` et n'est pas routée au-delà du lien.

## 4. Préfixe /64 et identification de l'interface

Un préfixe LAN IPv6 utilise normalement **/64** : 64 bits pour le réseau et 64 bits pour l'identifiant d'interface. Cette valeur est exigée par la configuration automatique SLAAC. L'identifiant peut être dérivé de l'adresse MAC avec le format EUI-64 ou généré aléatoirement par l'hôte.

## 5. Neighbor Discovery Protocol

Le NDP remplace ARP en IPv6. Il utilise des messages ICMPv6 :

| Message | Rôle |
| --- | --- |
| Router Solicitation | Un hôte demande un routeur sur le lien |
| Router Advertisement | Le routeur annonce le préfixe et sa link-local |
| Neighbor Solicitation | Résolution d'une adresse de voisin et détection d'adresse dupliquée |
| Neighbor Advertisement | Réponse contenant l'adresse MAC du voisin |

Sur Cisco IOS, la table des voisins se consulte avec `show ipv6 neighbors`. Elle correspond, en IPv6, à ce que le cache ARP représente en IPv4.

## 6. Vue d'ensemble des commandes utiles

| Commande Cisco IOS | Résultat |
| --- | --- |
| `ipv6 unicast-routing` | Active le routage IPv6 sur le routeur |
| `ipv6 address ... /64` | Attribue une adresse globale à l'interface |
| `show ipv6 interface brief` | État des interfaces et adresses IPv6 |
| `show ipv6 route` | Table de routage IPv6 |
| `ping ipv6` | Test de connectivité IPv6 |

⚠️ Sur un routeur Cisco IOS, la commande `ping` seule teste IPv4 : il faut utiliser `ping ipv6` pour tester une adresse IPv6.
