# Évaluation — Chapitre 12 : Tables de routage et routes statiques

## Questions (10 points)

1. Que signifie le code `C` dans `show ip route` ?
2. Que représente `[1/0]` dans une ligne de route statique ?
3. Quel est le rôle de la distance administrative ?
4. Quelle route est choisie pour `10.20.30.40` parmi `/0`, `/16` et `/24` ?
5. Quelle commande crée une route statique vers `192.168.30.0/24` via `10.0.12.2` ?
6. Que signifie l'astérisque dans `S* 0.0.0.0/0` ?
7. Pourquoi préférer le next-hop à l'interface sortante sur un lien Ethernet ?
8. Quelle commande affiche uniquement les routes statiques ?
9. Quelle commande montre les routeurs traversés jusqu'à une destination ?
10. Qu'est-ce qu'une route statique flottante ?

## Scénario de dépannage (10 points)

Dans la topologie R1—R2—R3, PC1 (`192.168.10.10`) ne joint pas PC3 (`192.168.30.10`). Sur R1, `show ip route` affiche `S 192.168.30.0/24 [1/0] via 10.0.12.2` et `C 10.0.12.0/30 is directly connected, GigabitEthernet0/1`. Le ping de R1 vers `10.0.12.2` réussit, mais `traceroute 192.168.30.10` s'arrête après R2. Décrire l'analyse et les vérifications à poursuivre.

## Corrigé des questions

1. Une route connectée : le réseau est directement atteignable via une interface active.
2. Distance administrative 1 et métrique 0 d'une route statique.
3. Elle mesure la fiabilité de la source ; la plus faible est préférée entre sources différentes.
4. Le préfixe `/24`, car c'est le plus long qui couvre l'adresse.
5. `ip route 192.168.30.0 255.255.255.0 10.0.12.2`.
6. Il signale la route par défaut, utilisée en dernier recours.
7. Le next-hop est résolu en ARP directement sur le voisin ; l'interface sortante exigerait le proxy ARP pour la destination finale.
8. `show ip route static`.
9. `traceroute <destination>`.
10. Une route statique avec une AD élevée, inactive tant qu'une meilleure route existe et activée en secours.

## Corrigé du scénario

- La route de R1 est valide : le next-hop `10.0.12.2` est dans le réseau connecté `10.0.12.0/30` et il est joignable. Le problème n'est donc pas sur R1.
- `traceroute` qui s'arrête après R2 indique que R2 ne sait pas où envoyer le paquet, ou que R3 ne répond pas.
- Sur R2, exécuter `show ip route 192.168.30.0` : vérifier la présence de `S ... via 10.0.23.2` et l'état `up/up` de `GigabitEthernet0/1`.
- Sur R3, vérifier le LAN connecté `192.168.30.0/24` et la route de retour vers `192.168.10.0/24` ou la route par défaut `S* 0.0.0.0/0 via 10.0.23.1`.
- Vérifier la passerelle de PC3 (`192.168.30.1`) et le masque `/24`, puis tester `ping 192.168.30.1` depuis PC3 et `ping 192.168.30.10` depuis R3.
- Corriger la route manquante avec `ip route`, puis refaire `traceroute` depuis R1 et `ping` depuis PC1.

## Grille de notation sur 20

| Élément | Points |
|---|---|
| Questions 1 à 5 | 5 × 1 = 5 |
| Questions 6 à 10 | 5 × 1 = 5 |
| Scénario : élimination de R1 et interprétation du traceroute | 3 |
| Scénario : vérifications sur R2 et R3 | 3 |
| Scénario : correction et validation finale | 4 |
| **Total** | **20** |
