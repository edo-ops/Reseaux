# Évaluation — Introduction à IPv6 sur Cisco IOS

## Consignes

Répondez aux dix questions suivantes (1,5 point chacune), puis traitez le scénario de dépannage (5 points). Total : 20 points. Citez des commandes Cisco IOS lorsque la question le demande.

## Questions

1. Combien de bits contient une adresse IPv6 et comment sont-ils représentés ?
2. Donnez la forme compressée de `2001:0DB8:0000:0000:0000:0000:0000:0001`.
3. Quelle règle interdit d'écrire deux fois le symbole `::` dans une adresse ?
4. Citez les préfixes des adresses link-local et multicast IPv6.
5. Quelle est la longueur normale d'un préfixe LAN IPv6 utilisé avec SLAAC ?
6. Quel message ICMPv6 annonce le préfixe et la passerelle à un PC en configuration automatique ?
7. Quelle commande active le routage IPv6 sur un routeur Cisco IOS ?
8. Quelle commande affiche les adresses IPv6 des interfaces et leur état ?
9. Quelle commande teste la connectivité vers `2001:db8:1:2::1` depuis un routeur Cisco IOS ?
10. Que remplace le protocole NDP par rapport à IPv4 ?

## Scénario de dépannage

Dans le TP-01, PC1 ne reçoit pas d'adresse IPv6 globale alors que PC2 en reçoit une. Les interfaces de R1 affichent `[up/up]` et `show ipv6 route` contient bien les routes connectées. Décrivez votre démarche : causes possibles, commandes Cisco IOS à exécuter sur R1 et contrôle à effectuer sur PC1.

## Corrigé des questions

1. 128 bits, représentés par huit groupes de 16 bits en hexadécimal séparés par des deux-points.
2. `2001:db8::1`.
3. `::` remplace une seule suite contiguë de groupes nuls ; on ne peut donc pas l'utiliser pour deux suites distinctes.
4. Link-local : `fe80::/10` ; multicast : `ff00::/8`.
5. /64.
6. Le Router Advertisement (RA), émis en réponse à une Router Solicitation ou périodiquement.
7. `ipv6 unicast-routing`, en mode de configuration globale.
8. `show ipv6 interface brief`.
9. `ping ipv6 2001:db8:1:2::1` (éventuellement avec l'option `source gigabitEthernet 0/1`).
10. NDP remplace ARP : il résout les adresses de voisin, annonce les routeurs et détecte les adresses dupliquées.

## Corrigé du scénario

1. PC2 fonctionne : le réseau et les principes SLAAC sont corrects. Le défaut est local au lien entre PC1 et R1 ou à la configuration de R1.
2. Sur R1, confirmer la présence de `ipv6 unicast-routing` dans `show running-config` et vérifier `show ipv6 interface brief` pour G0/1 : adresse `2001:db8:1:1::1/64` et link-local `fe80::1`.
3. Vérifier le préfixe annoncé avec `show ipv6 interface gigabitEthernet 0/1`. Si la commande `ipv6 address ... /64` est absente, aucun RA utile n'est émis.
4. Contrôler le câble et l'état de l'interface : un port `down/down` n'émet aucun RA. La commande `no shutdown` peut être nécessaire.
5. Sur PC1, exécuter `ipconfig` et vérifier que le mode IPv6 est bien « Auto Config ». Si aucune adresse n'apparaît malgré un RA valide, remplacer le câble ou le port dans Packet Tracer.

## Grille de notation sur 20 points

| Élément évalué | Points |
| --- | --- |
| Questions 1 à 5 | 7,5 |
| Questions 6 à 10 | 7,5 |
| Scénario : hiérarchie des vérifications cohérente | 2 |
| Scénario : commandes Cisco IOS pertinentes | 2 |
| Scénario : contrôle final sur PC1 | 1 |

⚠️ Une réponse qui modifie les routes statiques alors que seul le lien de PC1 est en cause est pénalisée : le RA est un phénomène local au lien.
