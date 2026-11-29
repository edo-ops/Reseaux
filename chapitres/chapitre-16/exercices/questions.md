# 16. Exercices — NAT et PAT

## Exercice 1 — Vocabulaire

Pour une PC d'adresse `192.168.10.20` qui accède au serveur `198.51.100.10` via R1 dont l'interface WAN est `203.0.113.1`, indiquer les quatre adresses : inside local, inside global, outside local et outside global.

## Exercice 2 — Masque générique

L'ACL de traduction doit sélectionner exactement le réseau `172.16.32.0/24`. Écrire la commande `access-list` correspondante et justifier le masque générique obtenu.

## Exercice 3 — Choix du mode

Un routeur dispose d'une seule adresse publique et de 40 postes qui doivent accéder à Internet simultanément. Le serveur interne `10.0.0.5` doit aussi être joignable de l'extérieur sur le port 8080. Quelles règles `ip nat inside source` faut-il employer ? Préciser les mots clés nécessaires.

## Exercice 4 — Lecture de table

Analyser la table ci-dessous et répondre : quelle machine interne a initié la session, quelle est l'adresse publique utilisée, et quelle entrée correspond à une publication permanente ?

```cisco
R1# show ip nat translations
Pro  Inside global         Inside local       Outside local        Outside global
tcp  203.0.113.1:8080      192.168.10.10:80   ---                  ---
icmp 203.0.113.1:4         192.168.10.20:4    198.51.100.10:4      198.51.100.10:4
```

## Exercice 5 — Dépannage

Un ping depuis `PC-LAN` vers `198.51.100.10` échoue et `show ip nat translations` reste vide. L'interface `Gi0/0` porte bien `ip nat inside`. Citer quatre causes possibles et la commande `show` permettant de vérifier chaque cause.
