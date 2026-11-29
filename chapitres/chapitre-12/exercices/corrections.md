# Corrigés — Chapitre 12 : Tables de routage et routes statiques

## Corrigé 1 — Lecture de table

- `S 192.168.30.0/24 [1/0] via 10.0.12.2` : route statique apprise par `ip route`, distance administrative 1, métrique 0, trafic envoyé au routeur `10.0.12.2`.
- `C 10.0.12.0/30 is directly connected, GigabitEthernet0/1` : réseau directement connecté à l'interface `GigabitEthernet0/1`, aucune commande de routage nécessaire.
- `S* 0.0.0.0/0 [1/0] via 10.0.12.2` : route par défaut statique, utilisée seulement si aucun préfixe plus spécifique ne correspond ; l'astérisque la signale.
- `[1/0]` se lit `[distance administrative/métrique]` ; `via` indique le prochain saut, résolu en adresse MAC par ARP.

## Corrigé 2 — Préfixe le plus long

- `172.16.20.15` → R4 : `/24` est le préfixe le plus long qui couvre cette adresse.
- `172.16.99.4` → R3 : seul `/16` couvre l'adresse, `/24` ne correspond pas.
- `192.0.2.10` → R2 : aucun préfixe spécifique ne correspond, la route par défaut est utilisée.

L'ordre dans lequel les commandes ont été saisies n'a aucune influence sur ce choix.

## Corrigé 3 — Distance administrative et métrique

La route statique d'AD 1 est installée : la distance administrative est comparée avant la métrique, et elle n'est de toute façon comparée qu'entre routes de même origine. Si la route statique devient flottante avec AD 200, la route OSPF (AD 110) prend le dessus et apparaît dans la table. La route flottante reste en configuration et servira de secours si OSPF disparaît.

## Corrigé 4 — Next-hop et interface sortante

```cisco
R1(config)# ip route 192.168.30.0 255.255.255.0 10.0.12.2
R1(config)# ip route 192.168.30.0 255.255.255.0 GigabitEthernet0/1
```

Avec le next-hop, R1 résout l'adresse MAC du voisin `10.0.12.2` : la trame est bien livrée au routeur suivant. Avec l'interface sortante, R1 tente de résoudre directement `192.168.30.10`, qui n'est pas sur le lien `/30` ; cela exige le *proxy ARP* sur R2 et n'est pas fiable. Le next-hop est donc à privilégier sur Ethernet.

## Corrigé 5 — Dépannage de connectivité

La route statique pointe vers `10.0.11.2`, qui n'appartient à aucun réseau connecté à R1 (le lien est `10.0.12.0/30`). IOS ne peut pas résoudre ce next-hop : la route est configurée mais inutilisable. La correction :

```cisco
R1(config)# no ip route 192.168.30.0 255.255.255.0 10.0.11.2
R1(config)# ip route 192.168.30.0 255.255.255.0 10.0.12.2
R1# show ip route 192.168.30.0
R1# ping 192.168.30.10
R1# traceroute 192.168.30.10
```

Il faut aussi confirmer que R2 et R3 ont la route de retour vers `192.168.10.0/24`, sinon la requête part mais la réponse ne revient pas.
