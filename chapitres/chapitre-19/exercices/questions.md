# 19. Exercices — questions (sans corrigé)

Répondez par écrit avant de consulter [corrections.md](corrections.md). Les réponses doivent rester dans le cadre Cisco IOS et Packet Tracer.

## Exercice 1 — Wildcard et portée

Un routeur possède une ACL étendue qui doit viser exactement les hôtes `192.168.20.0` à `192.168.20.15`. Donnez le réseau, le wildcard et la chaîne de correspondance IOS. Expliquez pourquoi `192.168.20.0 0.0.0.255` ne convient pas.

## Exercice 2 — Ordre des entrées

Une ACL contient, dans cet ordre :

```cisco
10 permit ip any any
20 deny ip 10.0.0.0 0.255.255.255 any log
```

Un paquet arrive avec la source `10.5.5.5`. Que se passe-t-il ? Proposez une correction sans supprimer l'ACL ni l'ôter de l'interface.

## Exercice 3 — Anti-spoofing

Sur une interface WAN, vous devez refuser les sources appartenant aux blocs RFC 1918, à l'adresse de boucle locale et au lien local, tout en journalisant. Écrivez les cinq ACE avec des numéros de séquence croissants et terminez par une règle finale.

## Exercice 4 — uRPF

Un routeur reçoit sur `Gi0/0` un paquet dont la source est `198.51.100.7`. La FIB contient une route vers cette adresse par `Gi0/1`. Décrivez le résultat en mode strict et en mode loose. Citez un cas où le mode strict rejette à tort un trafic légitime.

## Exercice 5 — Zone-based firewall

Vous devez autoriser seulement le HTTP et le HTTPS depuis la zone `INSIDE` vers la zone `OUTSIDE`, journaliser les autres flux et laisser revenir les réponses. Décrivez les objets à créer, leur ordre de configuration, et indiquez pourquoi un second zone-pair n'est pas indispensable pour les réponses.
