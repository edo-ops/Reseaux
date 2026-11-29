# 20. VPN GRE et IPsec site-à-site — concepts clés

## 1. Deux fonctions complémentaires

Un VPN site à site transporte le trafic de deux LAN à travers un réseau intermédiaire. GRE fournit le tuyau logique, IPsec en assure la confidentialité et l'authenticité.

| Fonction | GRE | IPsec |
|---|---|---|
| Encapsulation d'un paquet IP | oui, avec en-tête de 24 octets | oui, en mode tunnel |
| Chiffrement | non | oui, avec ESP |
| Authentification des pairs | non | oui, avec clé prépartagée ou certificat |
| Intégrité et anti-rejeu | non | oui, avec HMAC et numéro de séquence |
| Visualisation dans IOS | `show interfaces tunnel` | `show crypto ipsec sa` |

⚠️ GRE seul n'est pas un VPN sécurisé : l'en-tête et les données circulent en clair. Il est utilisé ici comme support de routage, protégé par IPsec.

## 2. Le tunnel GRE

`interface Tunnel` crée une interface logique de point à point. Le trafic routé vers cette interface est encapsulé dans un nouvel en-tête IP dont la source et la destination sont les adresses publiques des routeurs.

| Paramètre IOS | Rôle |
|---|---|
| `ip address` | adresse de l'extrémité logique du tunnel |
| `tunnel source` | adresse ou interface d'origine de l'en-tête externe |
| `tunnel destination` | adresse du pair distant |
| `tunnel mode gre ip` | encapsulation GRE dans IP, mode par défaut |
| `keepalive` | détection de la panne du pair |

GRE transporte aussi des protocoles non IP et conserve les en-têtes d'origine. ⚠️ Les adresses `tunnel source` et `tunnel destination` doivent être joignables par le réseau sous-jacent avant toute négociation IPsec.

## 3. IPsec : deux phases de négociation

La phase 1 établit un canal sécurisé bidirectionnel, la phase 2 y négocie les associations de données unidirectionnelles.

| Élément | Phase 1 ISAKMP | Phase 2 IPsec |
|---|---|---|
| Commande principale | `crypto isakmp policy` | `crypto ipsec transform-set` |
| Authentification | `authentication pre-share` | dérivée de la phase 1 |
| Chiffrement et hachage | `encr aes`, `hash sha` | `esp-aes`, `esp-sha-hmac` |
| Échange de clés | `group 2` ou supérieur | PFS facultatif |
| Durée de vie | `lifetime 3600` | par défaut 3600 secondes |

Une SA (*Security Association*) contient les clés, l'algorithme et le compteur de paquets. ⚠️ Les deux extrémités doivent partager exactement la même clé prépartagée et une politique compatible, sinon la phase 1 reste à `MM_NO_STATE`.

## 4. Trafic intéressant et crypto map

L'ACL de trafic intéressant désigne les paquets qui doivent être chiffrés. Dans ce chapitre, elle sélectionne le GRE entre les deux adresses publiques des routeurs.

| Routeur | Entrée de l'ACL |
|---|---|
| R1 | `permit gre host 203.0.113.1 host 198.51.100.2` |
| R2 | `permit gre host 198.51.100.2 host 203.0.113.1` |

Le crypto map lie le pair, le transform-set et l'ACL, puis s'applique à l'interface physique de sortie. ⚠️ Une ACL non symétrique est la cause la plus fréquente d'un tunnel monté d'un seul côté : les compteurs `encaps` et `decaps` ne progressent pas dans le même sens.

## 5. Observation des associations

| Commande | Information attendue |
|---|---|
| `show crypto isakmp sa` | état de la phase 1, idéalement `QM_IDLE` |
| `show crypto ipsec sa` | SPI, transform-set, compteurs `encaps` et `decaps` |
| `show interfaces tunnel 0` | état `up/up`, source et destination |
| `show ip route` | route distante passant par le tunnel |

Un tunnel ne se monte qu'au premier paquet intéressant. ⚠️ Un `ping` depuis l'interface publique du routeur ne déclenche pas toujours la négociation : il faut générer un trafic correspondant à l'ACL, par exemple un ping vers l'adresse de l'autre tunnel.

## 6. MTU et MSS

L'ajout de l'en-tête IP externe (20 octets), de l'en-tête GRE (24 octets) et de l'ESP réduit la taille utile d'un paquet. On fixe `ip mtu 1400` sur l'interface Tunnel et `ip tcp adjust-mss 1360`, soit 1400 moins les 40 octets des en-têtes TCP et IP interne.

⚠️ Sans ces réglages, les paquets de 1500 octets sont fragmentés ou abandonnés si le bit DF est positionné. Le test de validation est un transfert TCP avec `ip tcp adjust-mss` actif et un ping avec l'option `df-bit` sur une taille proche de 1400.
