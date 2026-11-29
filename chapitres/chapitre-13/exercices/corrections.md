# Corrigés détaillés : RIP et EIGRP

Retour aux [questions](questions.md).

## Exercice 1 — Vecteur distance

1. R1 retient la métrique **1 + 1 = 2 sauts** : on ajoute toujours un saut au vecteur reçu du voisin. L'annonce de R4 à 3 sauts donnerait une métrique de 4 et n'est donc pas retenue.
2. R1 transmet les paquets à **R2**, l'interface du successeur, car c'est le chemin de métrique minimale.
3. La nouvelle annonce de R2 donne une distance de 6, supérieure à l'ancienne. RIP active le **holddown timer** : la route reste utilisable pendant 180 s mais aucune annonce dégradée n'est acceptée. Le split horizon empêche R1 de renvoyer l'information vers R2. Après 240 s sans mise à jour valable, la route est supprimée.

## Exercice 2 — Timers RIP

1. Le timer invalid vaut 180 s : la route est marquée « possibly down » à **18 h 03**, et les voisins sont informés.
2. Le timer flush vaut 240 s : l'entrée est retirée à **18 h 04**.
3. Le holddown timer, également de 180 s, fait ignorer toute annonce de métrique supérieure pendant la période où le réseau peut encore être valide. Il évite d'accepter un faux successeur suite à une information périmée, au prix d'une convergence lente.

## Exercice 3 — Auto-summary

1. Sans `no auto-summary`, RIP récapitule au frontière de classe : 10.0.12.1/30 est annoncé comme **10.0.0.0/8**. Le 192.168.10.0/24, réseau de classe C, est annoncé tel quel.
2. Les voisins installent une route 10.0.0.0/8 via ce routeur. Tout trafic destiné à un réseau 10.x.x.x, y compris ceux qui ne sont pas réellement derrière R1, est envoyé vers lui : risque de trous noirs et de mauvaise convergence.
3. Saisir `no auto-summary` dans le mode `router rip` des trois routeurs. Avec RIP v2, le masque /30 est alors transporté dans l'update et la route 10.0.12.0/30 est apprise correctement.

## Exercice 4 — EIGRP DUAL

1. La condition de faisabilité est **AD < FD** (distance annoncée strictement inférieure à la distance viable locale). Ici 128256 < 281600 : **oui**, R3 est un feasible successor. La distance calculée locale de 307200 est supérieure à la FD de R2, ce qui est normal pour un chemin de secours.
2. DUAL retire le successeur R2 et promeut immédiatement R3 sans recalcul diffusé, car l'absence de boucle est déjà garantie. La convergence est quasi instantanée.
3. `show ip eigrp topology` affiche les successeurs préfixés `P`, la FD et les distances (calculée/annoncée) entre parenthèses.

## Exercice 5 — Choix de route et AD

1. La **route statique** est installée : AD 1, la plus faible. L'AD est comparé avant la métrique.
2. Il faut supprimer la statique avec `no ip route 192.168.30.0 255.255.255.0 ...`, puis retirer EIGRP (`no router eigrp 100`) ou augmenter son AD avec `distance eigrp 200 200`. Une fois EIGRP écarté, RIP (120) est retenu.
3. `show ip route 192.168.30.0` affiche « Known via », la distance, la métrique et l'interface de sortie. `show ip protocols` rappelle les AD par défaut (90 interne et 170 externe pour EIGRP, 120 pour RIP).
