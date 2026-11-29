# Exercices — Chapitre 12 : Tables de routage et routes statiques

Répondre par écrit avant de consulter les corrigés. Aucune réponse n'est donnée dans ce fichier.

## Exercice 1 — Lecture de table

Déchiffrer les trois lignes suivantes issues de `show ip route` :

```text
S    192.168.30.0/24 [1/0] via 10.0.12.2
C    10.0.12.0/30 is directly connected, GigabitEthernet0/1
S*   0.0.0.0/0 [1/0] via 10.0.12.2
```

Préciser l'origine de chaque route, la signification de `[1/0]`, de l'astérisque et du mot `via`.

## Exercice 2 — Préfixe le plus long

Un routeur possède les entrées `0.0.0.0/0` via R2, `172.16.0.0/16` via R3 et `172.16.20.0/24` via R4. Indiquer le next-hop retenu pour les destinations `172.16.20.15`, `172.16.99.4` et `192.0.2.10`. Justifier.

## Exercice 3 — Distance administrative et métrique

Une même destination est annoncée par une route statique (AD 1) et par OSPF (AD 110, coût 5). Laquelle est installée ? Que se passe-t-il si l'administrateur remplace la route statique par une route flottante d'AD 200 ?

## Exercice 4 — Next-hop et interface sortante

Donner les deux formes de la commande `ip route` pour atteindre `192.168.30.0/24` depuis R1 dont l'interface `GigabitEthernet0/1` est dans le réseau `10.0.12.0/30` et le voisin est `10.0.12.2`. Expliquer pourquoi la forme avec next-hop est préférable sur un lien Ethernet.

## Exercice 5 — Dépannage de connectivité

PC1 (`192.168.10.10`, passerelle `192.168.10.1`) ne peut pas joindre PC3 (`192.168.30.10`). Sur R1, `show ip route 192.168.30.0` affiche une route `S ... via 10.0.11.2`, alors que le lien vers R2 est `10.0.12.0/30`. Diagnostic et correction ?
