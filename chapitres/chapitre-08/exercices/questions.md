# Exercices — Routage inter-VLAN

Répondez par écrit ou dans Packet Tracer. Les corrigés détaillés sont dans [corrections.md](corrections.md).

## Exercice 1 — Rôle de la passerelle

PC1 (192.168.10.10/24, VLAN 10) ping PC2 (192.168.20.10/24, VLAN 20).

1. Pourquoi PC1 ne peut-il pas envoyer directement sa trame à PC2 ?
2. Quelle adresse PC1 doit-il utiliser comme passerelle ?
3. Que contient la table ARP de PC1 après une tentative de ping réussie ?

## Exercice 2 — Sous-interfaces

Donnez la séquence IOS complète pour configurer, sur `GigabitEthernet0/0`, une sous-interface pour le VLAN 30 avec l'adresse 192.168.30.1/24.

1. Que faut-il configurer sur l'interface physique avant les sous-interfaces ?
2. Pourquoi l'interface physique ne porte-t-elle pas d'adresse IP ?
3. Quelles commandes `show` permettent de vérifier le résultat ?

## Exercice 3 — SVI sur commutateur Layer 3

Un commutateur 3560 possède les VLAN 10 et 20 avec des ports d'accès actifs.

1. Quelle commande globale active le routage ?
2. Écrivez la configuration des deux SVI avec 192.168.10.1/24 et 192.168.20.1/24.
3. Quelles situations rendent une SVI `down/down` ou `up/down` ?

## Exercice 4 — Incohérence de trunk

Dans le TP 01, `show ip interface brief` sur R1 affiche `G0/0.10 up/up` et `G0/0.20 up/down`. Le trunk `SW1 G0/1` est actif et autorise les VLAN 10 et 20, mais SW2 n'a pas le VLAN 20.

1. Expliquez pourquoi la sous-interface `.20` est `up/down`.
2. Le ping de PC1 vers PC4 échoue : où la trame est-elle perdue ?
3. Donnez la commande corrective sur SW2 et la vérification associée.

## Exercice 5 — Comparaison des solutions

Comparez le router-on-a-stick et les SVI sur commutateur Layer 3 selon quatre critères : équipement utilisé, nombre de liens physiques, performances et évolutivité. Indiquez pour chacun un cas d'usage pertinent dans un réseau d'entreprise.
