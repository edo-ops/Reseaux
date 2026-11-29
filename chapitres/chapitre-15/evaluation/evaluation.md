# Évaluation : OSPF multi-zones et redistribution

## Questionnaire (10 questions, 1 point chacune)

1. Quelle zone doit relier toutes les zones non backbone ?
2. Quel routeur possède des interfaces dans deux zones OSPF ?
3. Quel code de route désigne une route inter-zones dans `show ip route` ?
4. Quel type de LSA annonce un préfixe inter-zones ?
5. Quel type de LSA annonce une route externe redistribuée ?
6. Quelle commande récapitule 192.168.30.0/24 et 192.168.31.0/24 sur un ABR ?
7. Pourquoi faut-il `subnets` avec `redistribute static` ?
8. Quelle est la métrique externe par défaut d'une route redistribuée ?
9. Quelle condition est requise pour que `default-information originate` émette une LSA ?
10. Quelle commande de vérification des ABR peut manquer dans Packet Tracer ?

## Corrigé

1. L'area 0, ou backbone.
2. L'ABR (Area Border Router).
3. `O IA`.
4. LSA de type 3, dite Summary LSA, générée par l'ABR.
5. LSA de type 5, générée par l'ASBR.
6. `area 10 range 192.168.30.0 255.255.254.0`, saisie dans le processus OSPF de l'ABR.
7. Sans `subnets`, IOS ne redistribue que les réseaux classful ; un /24 appartenant à une classe B ou A est ignoré.
8. 20, avec un type E2 par défaut.
9. Une route 0.0.0.0/0 doit être présente dans la table de routage de l'ASBR, sauf utilisation de l'option `always`.
10. `show ip ospf border-routers` ; utiliser `show ip route` et `show ip ospf database summary` en repli.

## Grille de notation sur 20 points

| Élément | Points |
| --- | --- |
| Questionnaire : 10 réponses correctes | 10 |
| Configuration ABR area 0 et area 10 correcte | 3 |
| Récapitulation et redistribution opérationnelles | 2 |
| Route par défaut diffusée et vérifiée | 2 |
| Ping inter-zones réussi et limites Packet Tracer documentées | 2 |
| Scénario de dépannage : diagnostic et correction | 1 |

## Scénario de dépannage

PC1 (192.168.10.10, area 0) ne peut pas joindre PC3 (192.168.30.10, area 10). Sur R1, `show ip ospf neighbor` affiche 2.2.2.2 en `FULL`. `show ip route` contient les réseaux connectés et 2.2.2.2/32 en `O`, mais aucune route `O IA`. Sur R2, `show ip ospf interface` indique que G0/1 est dans l'area 10 et que G0/0 est dans l'area 0.

1. Quelle est la cause la plus probable ?
2. Quelles vérifications supplémentaires confirment le diagnostic ?
3. Quelle correction appliquer sur R2 ?

### Corrigé du scénario

1. R2 est bien ABR, mais les réseaux de l'area 10 ne sont pas annoncés : la commande `network` correspondante est absente ou utilise un wildcard erroné. Sans LSA type 1 locale pour ces préfixes, l'ABR ne peut pas générer de LSA type 3 vers l'area 0.
2. `show running-config` sur R2 (section OSPF), `show ip ospf database router` dans l'area 10 et `show ip route` sur R3 pour voir si R3 annonce bien 192.168.30.0/24. Dans Packet Tracer, `show ip ospf database summary` peut être limité : s'appuyer sur `show ip route` de R1.
3. Dans `router ospf 1` sur R2, ajouter `network 10.0.23.0 0.0.0.3 area 10`. Vérifier que R3 annonce aussi son LAN (`network 192.168.30.0 0.0.0.255 area 10`), puis contrôler `show ip route` sur R1 : une route `O IA` doit apparaître. Refaire le ping. Si `area range` est configuré, le préfixe attendu est 192.168.30.0/23.
