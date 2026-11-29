# 20. Exercices — corrigés détaillés

Retour aux [questions](questions.md).

## Correction 1 — Rôle des couches

Le paquet d'origine contient les en-têtes IP interne, TCP ou UDP et les données. R1 ajoute l'en-tête GRE (4 octets minimum, 24 octets avec les champs courants), puis l'en-tête ESP, puis un nouvel en-tête IP dont la source est `203.0.113.1` et la destination `198.51.100.2`. Le routeur ISP lit uniquement cet en-tête externe et achemine le paquet : il ne voit ni l'adresse du LAN, ni le contenu chiffré.

Avec GRE seul, le trafic circule en clair : le tunnel fournit le routage et l'encapsulation, mais ni confidentialité, ni authentification du pair, ni intégrité cryptographique.

## Correction 2 — ACL intéressante miroir

```cisco
R1(config)# ip access-list extended ACL_VPN
R1(config-ext-nacl)# permit gre host 203.0.113.1 host 198.51.100.2
R2(config)# ip access-list extended ACL_VPN
R2(config-ext-nacl)# permit gre host 198.51.100.2 host 203.0.113.1
```

Les champs source et destination sont inversés sur le second routeur : ce qui est une sortie pour R1 est une entrée pour R2. Si R2 utilise l'ACL de R1 à l'identique, son trafic GRE sortant ne correspond pas à l'ACL, le crypto map ne chiffre rien et les compteurs restent à zéro. La phase 1 peut malgré tout s'établir si un autre paquet la déclenche, ce qui rend le diagnostic trompeur.

## Correction 3 — Phase 1 et phase 2

Paramètres possibles d'une `crypto isakmp policy` : `encr aes`, `hash sha`, `authentication pre-share`, `group 2` et `lifetime 3600`. Paramètres d'un transform-set : l'algorithme ESP de chiffrement `esp-aes` et l'algorithme d'intégrité `esp-sha-hmac`, auxquels s'ajoute le mode `tunnel`.

La clé prépartagée sert à authentifier le pair pendant la phase 1 et à dériver les matériels cryptographiques. Si les deux côtés n'utilisent pas exactement la même chaîne, l'authentification échoue et aucune SA n'est créée.

## Correction 4 — Interprétation des `show`

Trois causes et leurs vérifications :

1. Adresse du pair injoignable : `ping 198.51.100.2` depuis R1, puis `show ip route` pour confirmer la route par défaut.
2. Politique ISAKMP incompatible : `show crypto isakmp policy` des deux côtés pour comparer chiffrement, hachage, authentification et groupe.
3. Clé prépartagée erronée ou associée à la mauvaise adresse : `show running-config | include isakmp key`, puis comparaison littérale des deux clés.

En complément, `debug crypto isakmp` montre précisément le message d'authentification rejetée. ⚠️ Cette commande est à utiliser brièvement, puis à arrêter avec `undebug all`.

## Correction 5 — MTU et MSS

L'en-tête IP externe occupe 20 octets, l'en-tête GRE courant 24 octets et l'ESP environ 20 à 40 octets selon l'algorithme. La place utile passe donc d'environ 1500 à 1400 octets, d'où `ip mtu 1400` sur `Tunnel0`.

Le MSS est la charge TCP maximale : on retire au MTU du tunnel les 20 octets d'en-tête TCP et les 20 octets d'en-tête IP interne, soit `1400 - 40 = 1360`. La commande `ip tcp adjust-mss 1360` réécrit l'option MSS des paquets SYN transitant par l'interface.

Sans ces réglages, les paquets de 1500 octets dépassent le MTU disponible : ils sont fragmentés, ou abandonnés lorsque le bit DF est positionné. Le symptôme typique est un `ping` réussi pour les petites tailles mais un échec pour les grosses, et des applications TCP qui se bloquent pendant l'échange initial.
