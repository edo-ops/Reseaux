# 29. Exercices de conception — sans corrigé

Les corrigés détaillés sont dans [corrections.md](corrections.md). Travaillez sur le papier ou dans Packet Tracer avant de les consulter.

## Exercice 1 — Réglage HSRP

Le lien WAN de R-A1 tombe pendant 4 secondes puis revient. La priorité configurée est 110 avec un tracking de 30, R-A2 est à 100, les deux routeurs ont `preempt`.

1. Décrivez l'état HSRP pendant la panne, puis au rétablissement.
2. Que se passe-t-il si le `preempt` est retiré de R-A1 ?
3. Que se passe-t-il si le tracking vaut 5 au lieu de 30 ?
4. Proposez une valeur de `hold time` cohérente avec un objectif de bascule en moins de 10 secondes.

## Exercice 2 — Annonces OSPF et chemin des données

Un stagiaire ajoute `network 192.168.10.0 0.0.0.255 area 0` et `network 192.168.20.0 0.0.0.255 area 0` sur les routeurs d'entreprise.

1. Quel chemin le trafic PC-A vers PC-B emprunte-t-il ?
2. Pourquoi `show crypto ipsec sa` n'affiche-t-il aucun compteur qui progresse ?
3. Donnez deux méthodes pour empêcher ce détournement tout en gardant OSPF pour les loopbacks.

## Exercice 3 — NAT et exemption

Depuis PC-A, un ping vers PC-B crée une traduction PAT dans R-A1. Le tunnel est pourtant `up/up`.

1. Quelle est la cause la plus probable dans la route-map `NAT-EXEMPT` ?
2. Quelle ACL doit matcher le trafic `192.168.10.10 → 192.168.20.10` et que doit faire la séquence correspondante ?
3. Comment `show ip nat translations` et `show crypto ipsec sa` doivent-ils se présenter après correction ?

## Exercice 4 — Expansion multisite

Un troisième site C (LAN `192.168.30.0/24`, routeur R-C1 loopback `10.0.0.4/32`) doit rejoindre le réseau via R-ISP.

1. Proposez le plan d'adressage WAN, tunnel et routes statiques pour ce site.
2. Faut-il un troisième tunnel vers A et B, ou un tunnel en étoile ? Justifiez.
3. Quelles lignes de `crypto isakmp key`, `crypto map` et ACL devez-vous ajouter sur R-A1, R-B1 et R-C1 ?

## Exercice 5 — Supervision et sécurité

Le serveur `192.168.20.50` ne reçoit aucun log de R-A1, alors que R-A1 ping ce serveur.

1. Citez quatre causes possibles (service PT, configuration IOS, ACL, horloge).
2. Donnez la commande `show` ou le réglage associé à chaque cause.
3. Expliquez pourquoi `ntp server 10.0.0.9` est un préalable à l'analyse d'un incident multi-routeurs.
