# Exercices : OSPF multi-zones et redistribution

Répondez par écrit avant de consulter les [corrigés](corrections.md). Aucune réponse n'est donnée ici.

## Exercice 1 — Architecture en zones

Un domaine OSPF comporte les zones 0, 10 et 20. La zone 10 et la zone 20 sont reliées entre elles par un lien direct entre deux routeurs, sans passer par la zone 0.

1. Cette architecture est-elle valide ? Justifiez.
2. Quel rôle doit remplir le routeur qui relie la zone 10 à la zone 0 ?
3. Quelle solution IOS existe si le raccordement physique à l'area 0 est impossible ? Est-elle disponible dans Packet Tracer ?

## Exercice 2 — LSA et codes de route

1. Quel type de LSA un ABR génère-t-il pour annoncer un réseau de l'area 10 dans l'area 0 ?
2. Quel code apparaît dans `show ip route` sur R1 pour ce réseau ?
3. Quel type de LSA annonce une route statique redistribuée et quel code apparaît sur R3 ?

## Exercice 3 — Récapitulation

Sur l'ABR, on dispose des réseaux 192.168.30.0/24 et 192.168.31.0/24 dans l'area 10.

1. Quel préfixe unique les récapitule ?
2. Écrire la commande à saisir dans le processus OSPF.
3. Que se passe-t-il si l'un des deux sous-réseaux disparaît ?

## Exercice 4 — Redistribution

Un administrateur saisit `redistribute static` sans le mot-clé `subnets` sur l'ASBR. La table contient `172.16.99.0/24`.

1. La route sera-t-elle annoncée dans OSPF ? Pourquoi ?
2. Quelle métrique externe est utilisée par défaut ?
3. Quelle commande transforme la route en type E1 ?

## Exercice 5 — Route par défaut

R2 doit diffuser une route par défaut aux routeurs de l'area 10, mais sa table ne contient aucune route 0.0.0.0/0.

1. Que se passe-t-il avec `default-information originate` seul ?
2. Quelle option force la diffusion et quel est son risque ?
3. Quelle commande vérifie le code `O*E2` sur R3 ?
