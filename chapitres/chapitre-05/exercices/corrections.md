# Corrections détaillées — Introduction à IPv6

## Exercice 1 — Compression

1. `2001:0DB8:0000:0000:0000:0000:0000:0001` devient `2001:db8::1`. Les six groupes nuls consécutifs sont remplacés par `::` et les zéros en tête des groupes restants sont supprimés.
2. `FE80:0000:0000:0000:020C:29FF:FE12:3456` devient `fe80::20c:29ff:fe12:3456`. La suite de trois groupes nuls est remplacée par `::` et `020C` devient `20c`.
3. `2001:0DB8:0000:0012:0000:0000:0000:0002` devient `2001:db8:0:12::2`. La suite la plus longue de groupes nuls (trois groupes) est remplacée par `::` ; le premier groupe nul isolé est conservé sous la forme `0`.

⚠️ Le symbole `::` ne peut apparaître qu'une seule fois : s'il existait deux suites de zéros, seule la plus longue serait compressée.

## Exercice 2 — Types d'adresses

1. `2001:db8:1:1::1` : unicast globale, portée Internet (préfixe 2000::/32, ici adresse de documentation).
2. `fe80::1` : link-local, portée limitée au lien physique ; utilisée comme passerelle SLAAC et pour le NDP.
3. `ff02::1` : multicast, portée lien ; groupe de tous les noeuds du segment.
4. `::1` : boucle locale, portée limitée à l'hôte lui-même.

## Exercice 3 — Préfixe /64 et interface

Le SLAAC attend un identifiant d'interface de 64 bits : le préfixe occupe donc les 64 premiers bits, ce qui donne une longueur /64. Dans `2001:db8:1:1:20c:29ff:fe12:3456` :

- préfixe : `2001:db8:1:1::/64` ;
- identifiant d'interface : `20c:29ff:fe12:3456`.

Cet identifiant peut être construit avec le format EUI-64 à partir de l'adresse MAC (insertion de `ff:fe` au milieu et inversion d'un bit), ou généré aléatoirement par l'hôte. Le PC vérifie ensuite son unicité par détection d'adresse dupliquée.

## Exercice 4 — Commandes Cisco IOS

```cisco
enable
configure terminal
ipv6 unicast-routing
interface gigabitEthernet 0/1
 ipv6 address fe80::1 link-local
 ipv6 address 2001:db8:1:1::1/64
 no shutdown
 end
show ipv6 interface brief
show ipv6 route
```

`ipv6 unicast-routing` active le routage et les RA ; `ipv6 address ... link-local` fixe la passerelle annoncée ; `show ipv6 interface brief` confirme l'état `up/up` et `show ipv6 route` affiche les routes `C` et `L` correspondant au préfixe.

## Exercice 5 — SLAAC et dépannage

| Cause possible | Vérification Cisco IOS | Action |
| --- | --- | --- |
| Routage IPv6 non activé | `show running-config` et recherche de `ipv6 unicast-routing` | Saisir `ipv6 unicast-routing` en configuration globale |
| Interface désactivée ou en panne | `show ipv6 interface brief` | Vérifier le câblage puis saisir `no shutdown` |
| Préfixe incorrect ou absent sur l'interface | `show ipv6 interface gigabitEthernet 0/1` | Corriger `ipv6 address ... /64` |

Sur le PC Packet Tracer, la commande `ipconfig` permet de confirmer l'absence d'adresse global unicast et de passerelle. Si le routeur annonce correctement le préfixe mais que le PC reste sans adresse, vérifier que le mode IPv6 du PC est bien réglé sur « Auto Config » dans sa fenêtre Packet Tracer.
