# Évaluation : OSPF mono-zone

## Questionnaire (10 questions, 1 point chacune)

1. Quel algorithme OSPF utilise-t-il pour calculer les routes ?
2. Quelle est l'AD par défaut d'une route OSPF ?
3. Quelles sont les adresses multicast utilisées par OSPF ?
4. Quel est le timer hello par défaut sur un segment broadcast ?
5. Comment est élu le router-id lorsqu'aucune valeur n'est configurée ?
6. Quel est le rôle du DR ?
7. Quelle commande affiche la base de données LSA ?
8. Que signifie l'état `FULL/DR` dans `show ip ospf neighbor` ?
9. Quel est le coût OSPF d'une interface GigabitEthernet avec la référence Cisco par défaut ?
10. Quelle commande force le recalcul après un changement de router-id ?

## Corrigé

1. L'algorithme de Dijkstra, dit SPF (Shortest Path First), à partir de la LSDB.
2. 110.
3. 224.0.0.5 pour tous les routeurs OSPF et 224.0.0.6 pour le DR et le BDR.
4. 10 secondes, avec un dead timer de 40 secondes.
5. router-id configuré, sinon IP la plus haute d'une loopback active, sinon IP la plus haute d'une interface physique active.
6. Il centralise les échanges sur un segment broadcast et limite le nombre d'adjacences ; le BDR le secourt.
7. `show ip ospf database`.
8. L'adjacence est complète et le voisin est le Designated Router du segment.
9. 1, car Cisco utilise une bande passante de référence de 100 Mbit/s et un coût minimum de 1.
10. `clear ip ospf process`.

## Grille de notation sur 20 points

| Élément | Points |
| --- | --- |
| Questionnaire : 10 réponses correctes | 10 |
| Configuration OSPF complète (PID, router-id, network area 0, passive) | 3 |
| Adjacence et DR/BDR vérifiés par `show` | 3 |
| Ping réussi entre les deux LAN | 2 |
| Scénario de dépannage : diagnostic et correction | 2 |

## Scénario de dépannage

Le ping entre PC1 (192.168.10.10) et PC3 (192.168.30.10) échoue. Sur R1, `show ip ospf neighbor` n'affiche aucun voisin. `show ip ospf interface gigabitEthernet 0/1` indique « Internet Address 10.0.12.1/30, Area 0 » et « Hello timer 10s ». Sur R2, `show running-config` révèle `network 10.0.12.0 0.0.0.3 area 10` dans la section OSPF.

1. Quelle est la cause du problème ?
2. Quelle commande de vérification complète le diagnostic ?
3. Quelle correction appliquer ?

### Corrigé du scénario

1. Les interfaces connectées appartiennent à des zones différentes : R1 annonce le lien dans l'area 0 et R2 dans l'area 10. Les hello contiennent l'identifiant de zone : ils sont ignorés et aucun voisinage ne se forme.
2. `show ip ospf neighbor` sur R2 confirme l'absence de R1 ; `debug ip ospf hello` montre des hello reçus avec une area mismatch. `show ip protocols` rappelle les zones actives.
3. Sur R2, entrer `router ospf 1`, puis `no network 10.0.12.0 0.0.0.3 area 10` et `network 10.0.12.0 0.0.0.3 area 0`. Vérifier ensuite `show ip ospf neighbor` (état FULL) et refaire le ping. Si un router-id a été modifié entre-temps, terminer par `clear ip ospf process`.
