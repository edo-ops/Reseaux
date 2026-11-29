# Exercices — Introduction à IPv6 sur Cisco IOS

Répondez aux cinq exercices sans consulter les corrigés. Les réponses doivent utiliser la notation IPv6 normalisée et citer, si besoin, la commande Cisco IOS exacte.

## Exercice 1 — Compression

Comprimez les adresses IPv6 suivantes en appliquant les deux règles de réduction vues au cours :

1. `2001:0DB8:0000:0000:0000:0000:0000:0001`
2. `FE80:0000:0000:0000:020C:29FF:FE12:3456`
3. `2001:0DB8:0000:0012:0000:0000:0000:0002`

## Exercice 2 — Types d'adresses

Pour chacune des adresses ci-dessous, indiquez sa famille (unicast globale, link-local, multicast, boucle locale) et sa portée :

1. `2001:db8:1:1::1`
2. `fe80::1`
3. `ff02::1`
4. `::1`

## Exercice 3 — Préfixe /64 et interface

Expliquez pourquoi un préfixe LAN IPv6 utilise normalement une longueur de /64. Dans l'adresse `2001:db8:1:1:20c:29ff:fe12:3456`, séparez la partie préfixe de l'identifiant d'interface et indiquez comment cet identifiant peut être obtenu par SLAAC.

## Exercice 4 — Commandes Cisco IOS

Un routeur possède une interface GigabitEthernet0/1 dans le préfixe `2001:db8:1:1::/64` avec la link-local `fe80::1`. Écrivez la séquence de commandes Cisco IOS permettant d'activer le routage IPv6, de configurer l'interface, puis de vérifier son état et la table de routage.

## Exercice 5 — SLAAC et dépannage

Un PC Packet Tracer configuré en « Auto Config » n'obtient aucune adresse IPv6 globale. Donnez trois causes possibles liées au routeur ou au lien, la commande Cisco IOS permettant de vérifier chacune d'elles et la commande à exécuter sur le PC pour confirmer le diagnostic.
