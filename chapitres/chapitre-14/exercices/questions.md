# Exercices : OSPF mono-zone

Répondez par écrit avant de consulter les [corrigés](corrections.md). Aucune réponse n'est fournie ici.

## Exercice 1 — État de lien et vecteur distance

1. Quelle est la différence fondamentale entre les informations échangées par OSPF et par RIP ?
2. Que contient une LSA de type 1 ?
3. Pourquoi tous les routeurs d'une même zone doivent-ils avoir une LSDB identique ?

## Exercice 2 — Router-id

Un routeur possède trois interfaces actives : G0/0 en 192.168.1.1/24, G0/1 en 10.0.0.1/30 et Loopback0 en 9.9.9.9/32. Aucun `router-id` n'est configuré.

1. Quel sera le router-id élu ?
2. Quel ordre de priorité explique ce choix ?
3. Quelle commande force le router-id 1.1.1.1 et comment l'appliquer immédiatement ?

## Exercice 3 — Dr et BDR

Sur un segment broadcast, quatre routeurs ont les priorités suivantes : R1 = 1, R2 = 10, R3 = 5, R4 = 0.

1. Quels routeurs deviennent DR et BDR si l'élection a lieu dans cet ordre ?
2. Que devient le rôle de R4 ?
3. Que se passe-t-il si R1 est redémarré avec une priorité 20 ?

## Exercice 4 — Coût OSPF

Une liaison FastEthernet à 100 Mbit/s et une liaison série à 64 kbit/s relient le même réseau à deux routeurs.

1. Calculer le coût OSPF de chaque liaison avec une référence de 100 Mbit/s.
2. Quel chemin sera préféré ?
3. Quelle commande permet de remplacer le coût calculé par la valeur 20 ?

## Exercice 5 — Dépannage d'adjacence

Sur R1, `show ip ospf neighbor` affiche le voisin R2 en état `EXSTART` depuis plusieurs minutes.

1. Quelles sont les causes probables ?
2. Quelles commandes permettent de confirmer le diagnostic ?
3. Quel état doit être atteint pour considérer l'adjacence comme terminée ?
