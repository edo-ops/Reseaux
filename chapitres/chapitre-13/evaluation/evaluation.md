# Évaluation : RIP et EIGRP

## Questionnaire (10 questions, 1 point chacune)

1. Quelle est la métrique maximale utilisable dans RIP ?
2. Quel est le multicast utilisé par RIP version 2 ?
3. À quelle fréquence RIP envoie-t-il ses mises à jour par défaut ?
4. Que supprime la commande `no auto-summary` ?
5. Quel est l'AD d'une route EIGRP interne ?
6. Quel numéro faut-il faire correspondre entre deux routeurs EIGRP ?
7. Quelle commande affiche la base de données RIP ?
8. Que signifie le préfixe `P` dans `show ip eigrp topology` ?
9. Quel mécanisme interdit de renvoyer une route vers le voisin dont on l'a apprise ?
10. Pourquoi EIGRP converge-t-il plus vite que RIP en présence d'un feasible successor ?

## Corrigé

1. 15 sauts ; 16 signifie réseau inaccessible.
2. 224.0.0.9 (RIP v1 utilisait le broadcast 255.255.255.255).
3. Toutes les 30 secondes, avec une petite gigue aléatoire.
4. La récapitulation automatique au frontière de classe de RIP (par exemple 10.0.12.0/30 annoncé en 10.0.0.0/8).
5. 90 ; l'AD externe EIGRP vaut 170 et RIP vaut 120.
6. Le numéro de système autonome, par exemple 100 dans `router eigrp 100`.
7. `show ip rip database`.
8. « Passive » : route stable avec un successeur valide, aucun recalcul DUAL en cours.
9. Le split horizon ; le poison reverse l'autorise avec une métrique infinie (16).
10. DUAL promeut immédiatement le feasible successor, dont l'absence de boucle est garantie par la condition AD < FD, sans attendre de timers.

## Grille de notation sur 20 points

| Élément | Points |
| --- | --- |
| Questionnaire : 10 réponses correctes | 10 |
| Configuration RIP complète et fonctionnelle (version 2, auto-summary, network, passive) | 3 |
| Configuration EIGRP complète et fonctionnelle (AS, wildcard, passive) | 3 |
| Vérification par `show` et interprétation des AD et métriques | 2 |
| Scénario de dépannage : diagnostic et commande corrective | 2 |

## Scénario de dépannage

Depuis PC1 (192.168.10.10), le ping vers PC3 (192.168.30.10) échoue. Sur R1, `show ip route` affiche uniquement les réseaux connectés 192.168.10.0/24 et 10.0.12.0/30. `show ip protocols` indique « Routing Protocol is rip », avec « Sending updates every 30 seconds ». Sur R2, `show ip protocols` indique EIGRP uniquement.

1. Quelle est la cause du problème ?
2. Quelle commande confirme-t-elle le diagnostic sur R1 ?
3. Quelle correction appliquer ?

### Corrigé du scénario

1. Les protocoles ne correspondent pas : R1 exécute RIP alors que R2 exécute EIGRP. Aucun update n'est échangé entre eux, donc R1 n'apprend ni 192.168.20.0/24 ni 192.168.30.0/24.
2. `show ip protocols` sur R2 (absence de RIP) et `show ip rip database` sur R1 (aucune route apprise de 10.0.12.2) confirment le diagnostic. `debug ip rip` montrerait des updates émis sans réception.
3. Harmoniser les trois routeurs : soit `no router eigrp 100` puis configuration de RIP v2 sur R2 et R3, soit `no router rip` puis configuration de `router eigrp 100` sur R1. Vérifier ensuite avec `show ip route rip` ou `show ip eigrp neighbors`, puis refaire le ping.
