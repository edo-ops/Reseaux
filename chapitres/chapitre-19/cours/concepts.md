# 19. Filtrage avancé et pare-feu Cisco — concepts clés

## 1. ACL standard et ACL étendue

Une ACL (*Access Control List*) est une liste ordonnée d'entrées appelées ACE (*Access Control Entry*). Le routeur lit la liste de haut en bas et s'arrête à la première correspondance : c'est la règle du *first match*.

| Critère | ACL standard | ACL étendue |
|---|---|---|
| Plage numérique IOS | 1 à 99 et 1300 à 1999 | 100 à 199 et 2000 à 2699 |
| Critères de correspondance | adresse source seulement | source, destination, protocole, port, drapeaux TCP |
| Emplacement conseillé | près de la destination | près de la source |
| Nom alphanumérique | accepté | accepté et recommandé |

⚠️ Une ACL se termine toujours par un `deny ip any any` implicite, invisible dans la configuration. Une ACL appliquée à une interface bloque donc tout ce qui n'a pas été explicitement autorisé.

## 2. Anatomie d'une ACE étendue

| Champ | Exemple | Rôle |
|---|---|---|
| Action | `permit` ou `deny` | autorise ou rejette le paquet |
| Protocole | `ip`, `tcp`, `udp`, `icmp`, `gre` | famille de trafic concernée |
| Source | `host 192.168.10.10` | adresse ou réseau d'origine |
| Destination | `any` | adresse ou réseau visé |
| Opérateur | `eq 443`, `established` | port ou état de la session |
| Option | `log` | journalisation du paquet correspondant |

Le wildcard est le complément binaire du masque : `0` impose une correspondance exacte du bit, `1` l'ignore.

| Réseau visé | Masque | Wildcard | Forme courte |
|---|---|---|---|
| 192.168.10.0/24 | 255.255.255.0 | 0.0.0.255 | `192.168.10.0 0.0.0.255` |
| 192.168.10.10/32 | 255.255.255.255 | 0.0.0.0 | `host 192.168.10.10` |
| 0.0.0.0/0 | 0.0.0.0 | 255.255.255.255 | `any` |

## 3. Journalisation des refus

Le mot-clé `log` émet un message syslog à chaque correspondance ; `log-input` ajoute l'interface d'entrée et l'adresse de couche 2. Le message `%SEC-6-IPACCESSLOGP` est consultable avec `show logging`, et les compteurs avec `show ip access-lists`.

⚠️ Sur un lien exposé, journaliser chaque paquet refusé peut saturer la mémoire tampon et consommer le processeur. On journalise les règles d'anti-spoofing et la règle finale, puis on limite la verbosité avec `logging buffered` et `no logging console`.

## 4. Anti-spoofing en entrée de WAN

Le filtrage d'entrée (*ingress filtering*, BCP 38, RFC 2827 et RFC 3704) refuse tout paquet dont l'adresse source n'est pas plausible sur l'interface concernée.

| Préfixe source | Origine de la règle | Décision sur une interface WAN publique |
|---|---|---|
| 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 | RFC 1918 | refuser et journaliser |
| 127.0.0.0/8 | boucle locale | refuser et journaliser |
| 169.254.0.0/16 | adresse de lien local | refuser et journaliser |
| 224.0.0.0/4 | multicast | refuser en entrée d'un lien point à point |
| 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 | RFC 5737 | refuser, préfixes de documentation |
| 100.64.0.0/10 | RFC 6598 | refuser sur un WAN public |

⚠️ Dans le TP, le bloc de documentation sert à simuler un fournisseur : c'est une convention pédagogique. En production, ces adresses doivent aussi être refusées.

## 5. Validation de la route inverse (uRPF)

`ip verify unicast reverse-path` compare l'adresse source reçue avec la table de routage (FIB). En mode *strict*, la route de retour doit sortir par la même interface ; en mode *loose*, toute route valide suffit.

| Mode | Table consultée | Comportement | Usage typique |
|---|---|---|---|
| strict | table FIB | interface de retour identique | client isolé, une seule sortie |
| loose | table de routage | n'importe quelle route valide | environnement multihomé |

⚠️ Le mode strict rejette légitimement le trafic des réseaux multihomés asymétriques. Sans route dans la FIB, le paquet est abandonné avant toute ACL.

## 6. Aperçu du zone-based firewall

| Objet | Rôle |
|---|---|
| `zone security` | regroupe les interfaces de même niveau de confiance |
| `zone-pair security` | définit un sens de trafic entre deux zones |
| `class-map type inspect` | sélectionne le trafic à traiter |
| `policy-map type inspect` | applique `inspect`, `pass` ou `drop` |
| `zone-member security` | attache une interface à une zone |

L'action `inspect` crée un état et autorise le retour ; `pass` laisse passer sans état ; `drop` et `reset` rejettent. ⚠️ Le trafic entre deux interfaces de la même zone n'est pas filtré par la politique. Une ACL d'interface continue d'être évaluée en premier et reste nécessaire pour protéger la gestion du routeur.
