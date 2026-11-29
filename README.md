# Réseau — De débutant à ingénieur réseau

Un parcours progressif, **entièrement basé sur Cisco Packet Tracer et Cisco IOS**, qui mène des premiers concepts aux architectures d'entreprise complètes. Chaque chapitre suit la même structure : comprendre, pratiquer, vérifier, évaluer.

## La vision

Trois piliers structurent la formation :

| Pilier | Ce que vous faites | Ressources |
|---|---|---|
| **Comprendre** | Lire les concepts, regarder les schémas, relier les couches OSI/TCP-IP aux commandes | `cours/`, `cours/schemas/` |
| **Pratiquer** | Reproduire des laboratoires guidés dans Packet Tracer et observer les `show` | `labs/TP-01/` |
| **Maîtriser** | Résoudre des exercices sans assistance, dépanner, passer une évaluation et livrer un projet | `exercices/`, `evaluation/`, `projets/` |

> ⚠️ **Périmètre technique** : ce dépôt utilise **uniquement Cisco Packet Tracer 8.x et Cisco IOS**. Aucun Linux, Wireshark, GNS3/EVE-NG, Python ou Ansible n'est nécessaire. Les notions d'administration et d'automatisation sont abordées avec les outils natifs de l'IOS (modèles de configuration, archive, commandes `show`).

## Prérequis

- **Logiciel** : Cisco Packet Tracer 8.x (téléchargement gratuit via [Cisco Networking Academy](https://www.netacad.com/cisco-packet-tracer)).
- **Matériel simulé** : routeurs 1941/2911, switches 2960, PC et serveurs génériques Packet Tracer. Aucun équipement physique n'est requis.
- **Connaissances** : savoir utiliser un ordinateur et lire une adresse IP. Aucun prérequis réseau n'est exigé au départ.
- **Méthode** : sauvegarder le fichier `.pkt` avant chaque lab et exécuter `copy running-config startup-config` une fois la configuration validée.

## Progression — les 6 phases

| Phase | Niveau | Objectif | Projet de phase |
|---|---|---|---|
| [Phase 1 — Fondamentaux](phases/phase-01.md) | Débutant | Comprendre le réseau, l'OSI, Ethernet, IPv4/IPv6 et les transports | Construire un petit réseau local fonctionnel |
| [Phase 2 — Switching et LAN](phases/phase-02.md) | Débutant / intermédiaire | Configurer switches, VLAN, trunk, STP, EtherChannel, DHCP/DNS | Concevoir le réseau d'une entreprise avec plusieurs services |
| [Phase 3 — Routage et interconnexion](phases/phase-03.md) | Intermédiaire | Routage statique, RIP/EIGRP, OSPF, NAT/PAT, ACL | Interconnecter plusieurs agences |
| [Phase 4 — Services et sécurité](phases/phase-04.md) | Intermédiaire / avancé | SSH, filtrage, GRE/IPsec, HTTPS, QoS, haute disponibilité, supervision | Sécuriser une infrastructure multisite |
| [Phase 5 — Administration et ingénierie IOS](phases/phase-05.md) | Avancé | Administration IOS, archivage de configuration, dépannage et documentation | Exploiter une infrastructure documentée et cohérente |
| [Phase 6 — Projets de synthèse](phases/phase-06.md) | Expert | Architecture complète, redondance, sécurité périmétrique, audit | Concevoir, déployer, tester et documenter un SI réseau |

## Sommaire interactif des chapitres

Chaque titre ouvre directement le `README.md` du chapitre, qui contient ses objectifs, ses prérequis et les liens vers toutes ses ressources.

### Phase 1 — Fondamentaux

| N° | Chapitre | Compétences acquises |
|---|---|---|
| 01 | [Introduction aux réseaux et modèles OSI/TCP-IP](chapitres/chapitre-01/README.md) | Couches, encapsulation, PDU, premiers pas sur le CLI IOS |
| 02 | [Ethernet, adresses MAC et ARP](chapitres/chapitre-02/README.md) | Trames, table MAC, cache ARP, domaines de diffusion |
| 03 | [Adressage IPv4, masques et subnetting](chapitres/chapitre-03/README.md) | CIDR, VLSM, /30, configuration `ip address` |
| 04 | [TCP, UDP et ICMP](chapitres/chapitre-04/README.md) | Handshake, ports, diagnostics `ping` et `traceroute` |
| 05 | [Introduction à IPv6 sur Cisco IOS](chapitres/chapitre-05/README.md) | Adresses globales et link-local, `show ipv6 route` |

### Phase 2 — Switching et LAN

| N° | Chapitre | Compétences acquises |
|---|---|---|
| 06 | [Configuration de base d'un switch Cisco IOS](chapitres/chapitre-06/README.md) | Modes IOS, sécurité d'accès, SSH, sauvegarde |
| 07 | [VLAN et trunk 802.1Q](chapitres/chapitre-07/README.md) | `switchport access/trunk`, `show vlan brief` |
| 08 | [Routage inter-VLAN](chapitres/chapitre-08/README.md) | Router-on-a-stick, sous-interfaces, SVI |
| 09 | [STP et RSTP](chapitres/chapitre-09/README.md) | Root bridge, portfast, bpduguard, `show spanning-tree` |
| 10 | [EtherChannel et agrégation de liens](chapitres/chapitre-10/README.md) | LACP, port-channel, résilience de lien |
| 11 | [DHCP et DNS avec Cisco IOS et Packet Tracer](chapitres/chapitre-11/README.md) | Pool DHCP, relais, serveur PT DNS, `ip name-server` |

### Phase 3 — Routage et interconnexion

| N° | Chapitre | Compétences acquises |
|---|---|---|
| 12 | [Tables de routage et routes statiques](chapitres/chapitre-12/README.md) | AD, métrique, route par défaut, `show ip route` |
| 13 | [RIP et EIGRP](chapitres/chapitre-13/README.md) | Distance vecteur, convergence, `show ip protocols` |
| 14 | [OSPF mono-zone](chapitres/chapitre-14/README.md) | Voisinage, DR/BDR, LSA, `show ip ospf neighbor` |
| 15 | [OSPF multi-zones et redistribution](chapitres/chapitre-15/README.md) | ABR, résumé, routes externes |
| 16 | [NAT et PAT](chapitres/chapitre-16/README.md) | Overload, NAT statique, `show ip nat translations` |
| 17 | [ACL standards et étendues](chapitres/chapitre-17/README.md) | Wildcards, ordre des règles, anti-spoofing |

### Phase 4 — Services et sécurité

| N° | Chapitre | Compétences acquises |
|---|---|---|
| 18 | [Sécurité de base et accès distant SSH](chapitres/chapitre-18/README.md) | `enable secret`, SSH v2, `login block-for` |
| 19 | [Filtrage avancé et pare-feu Cisco](chapitres/chapitre-19/README.md) | ACL avec `log`, uRPF, ZBFW en aperçu |
| 20 | [VPN GRE et IPsec site-à-site](chapitres/chapitre-20/README.md) | Tunnel GRE, ISAKMP/IPsec, crypto map |
| 21 | [PKI, TLS et HTTPS sur équipements Cisco](chapitres/chapitre-21/README.md) | RSA, certificats, `ip http secure-server` |
| 22 | [QoS avec MQC](chapitres/chapitre-22/README.md) | `class-map`, `policy-map`, `show policy-map interface` |
| 23 | [Haute disponibilité HSRP et VRRP](chapitres/chapitre-23/README.md) | VIP, priorité, preempt, bascule |
| 24 | [Supervision SNMP, syslog et NTP](chapitres/chapitre-24/README.md) | Traps, logs, stratum, compteurs d'interface |

### Phase 5 — Administration et ingénierie IOS

| N° | Chapitre | Compétences acquises |
|---|---|---|
| 25 | [Administration IOS avancée](chapitres/chapitre-25/README.md) | Inventaire, CDP/LLDP, sauvegarde, `show tech-support` |
| 26 | [Modèles de configuration, archivage et cohérence](chapitres/chapitre-26/README.md) | `archive`, comparaison, restauration, conventions |
| 27 | [Méthodologie de dépannage et documentation réseau](chapitres/chapitre-27/README.md) | Diagnostic en 6 étapes, journal d'incident, livrables |

### Phase 6 — Projets de synthèse

| N° | Chapitre | Compétences acquises |
|---|---|---|
| 28 | [Projet — Réseau d'entreprise complet](chapitres/chapitre-28/README.md) | Architecture LAN, services, recette |
| 29 | [Projet — Réseau multisite redondant](chapitres/chapitre-29/README.md) | VPN, OSPF, HSRP, supervision |
| 30 | [Projet final — SI réseau d'entreprise](chapitres/chapitre-30/README.md) | Conception, déploiement, audit et soutenance |

## Structure standard d'un chapitre

```
chapitre-XX/
├── README.md                 # objectifs, prérequis, sommaire du chapitre
├── cours/
│   ├── concepts.md           # explications théoriques
│   ├── fonctionnement.md     # mécanismes et exemples de configuration IOS
│   └── schemas/
│       └── diagrammes.md     # schémas Mermaid
├── labs/
│   └── TP-01/
│       ├── README.md         # TP guidé pas à pas
│       ├── topology.md       # topologie Mermaid
│       ├── addressing.md     # plan d'adressage
│       └── configurations/
│           └── running-config.txt
├── exercices/
│   ├── questions.md          # exercices sans assistance
│   └── corrections.md        # corrigés détaillés
├── evaluation/
│   └── evaluation.md         # quiz, grille et scénario de dépannage
└── ressources/
    └── references.md         # liens et références
```

Chaque chapitre contient obligatoirement : objectifs pédagogiques, prérequis, explications théoriques, schémas explicatifs, exemples de configuration, TP guidé, exercices sans assistance, corrections détaillées, scénario de dépannage et évaluation des acquis.

## TP téléchargeables

Les configurations IOS sont fournies en texte dans `labs/TP-01/configurations/running-config.txt` : copiez-les dans le CLI des équipements Packet Tracer, puis enregistrez votre propre fichier `.pkt`. Les topologies sont décrites en Mermaid dans `labs/TP-01/topology.md` et quelques-unes disposent d'un `topology.png`.

## Projets finaux

Les projets sont décrits dans [projets/README.md](projets/README.md) avec difficulté, cahier des charges, contraintes, tests d'acceptation et grille d'évaluation :

| Projet | Niveau | Compétences |
|---|---|---|
| [Réseau domestique](projets/projet-01-reseau-domestique/README.md) | Débutant | IP, DHCP, DNS |
| [Réseau PME](projets/projet-02-reseau-pme/README.md) | Débutant | VLAN, switching |
| [Réseau multi-bâtiments](projets/projet-03-multi-batiments/README.md) | Intermédiaire | Routage, OSPF |
| [Interconnexion de sites](projets/projet-04-interconnexion-sites/README.md) | Intermédiaire | VPN, NAT |
| [Infrastructure sécurisée](projets/projet-05-infrastructure-securisee/README.md) | Avancé | ACL, PKI, HTTPS |
| [SI multisite complet](projets/projet-06-si-multisite/README.md) | Expert | Architecture, HA, supervision |

## Conventions

Les règles de nommage, de rédaction et de validation sont décrites dans [CONVENTIONS.md](CONVENTIONS.md) : noms d'équipements, plan d'adressage, blocs de code IOS, schémas Mermaid, liens relatifs et contrôle qualité avant publication.

## Licence

Ce cours est distribué sous licence [CC BY-SA 4.0](LICENCE.md) : vous pouvez l'utiliser, l'adapter et le partager, y compris à des fins commerciales, à condition de créditer l'auteur et de partager vos modifications sous la même licence.
