# 20. Exercices — questions (sans corrigé)

Répondez par écrit avant de consulter [corrections.md](corrections.md). Toutes les réponses doivent rester dans le cadre Cisco IOS et Packet Tracer.

## Exercice 1 — Rôle des couches

Un routeur R1 encapsule un paquet LAN dans GRE puis dans IPsec. Décrivez l'ordre des en-têtes ajoutés et précisez ce que voit le routeur ISP intermédiaire. Que manque-t-il si seule la configuration GRE est présente ?

## Exercice 2 — ACL intéressante miroir

R1 a pour adresse publique `203.0.113.1` et R2 pour adresse publique `198.51.100.2`. Écrivez les deux ACL intéressantes. Que se passe-t-il si l'ACL de R2 est identique à celle de R1 ?

## Exercice 3 — Phase 1 et phase 2

Citez quatre paramètres d'une `crypto isakmp policy` et deux paramètres d'un `crypto ipsec transform-set`. Expliquez pourquoi la clé prépartagée doit être strictement identique des deux côtés.

## Exercice 4 — Interprétation des `show`

`show crypto isakmp sa` affiche `MM_NO_STATE` et `show crypto ipsec sa` ne montre aucun compteur. Proposez trois causes possibles et la commande permettant de vérifier chacune.

## Exercice 5 — MTU et MSS

Calculez la place occupée par les en-têtes ajoutés : IP externe, GRE et ESP. Justifiez la valeur `ip mtu 1400` puis `ip tcp adjust-mss 1360`. Décrivez le symptôme observé si ces réglages sont absents.
