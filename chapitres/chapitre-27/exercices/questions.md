# Exercices — Méthodologie de dépannage et documentation

## Exercice 1 — Classer les symptômes

Pour chacun des symptômes suivants, indiquez la couche à examiner en priorité et la première commande IOS à exécuter : interface `down/down`, VLAN absent de `show vlan brief`, `ping` qui échoue alors que l'interface est `up/up`, service SSH refusé alors que le `ping` passe.

## Exercice 2 — Délimiter un incident

Un utilisateur annonce : « Internet ne fonctionne plus ». Formulez trois questions à poser avant toute commande, puis donnez les deux premières vérifications IOS sur le routeur de site.

## Exercice 3 — Lire une table de routage

`show ip route` contient `S 192.168.20.0/24 [1/0] via 10.0.0.2` et `C 10.0.0.0/24 is directly connected, GigabitEthernet0/0`. Un `ping 192.168.20.10` échoue. Que prouvent ces lignes ? Quelles vérifications font suite : adresse de l'hôte, passerelle, ACL, `traceroute` ? Justifiez l'ordre choisi.

## Exercice 4 — Compteurs d'ACL

La sortie de `show access-lists` montre `10 permit tcp any any eq 22 (0 matches)` alors que la liste est appliquée en entrée sur `g0/0`. Interprétez le compteur à zéro et proposez trois causes possibles avant de modifier l'ACL.

## Exercice 5 — Rapport d'incident

Rédigez un rapport d'incident structuré pour la panne suivante : après une intervention sur SW1, les PC du VLAN 10 derrière SW2 ne joignent plus la passerelle. `show interfaces trunk` sur SW1 indique « Vlans allowed on trunk : 20 ». Votre rapport doit contenir : périmètre, étapes de diagnostic, cause racine, correctif IOS, vérification et livrables à mettre à jour.

⚠️ Vérifiez vos réponses avec [corrections.md](corrections.md) et le support [fonctionnement.md](../cours/fonctionnement.md).
