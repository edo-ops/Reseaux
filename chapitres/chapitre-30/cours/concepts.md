# 30. Concepts clés — Système d'information réseau et audit

## 1. Un projet final est un système, pas une addition de labs

Un SI réseau se définit par des **flux** : qui parle à qui, avec quels protocoles, sous quelles contraintes et avec quelle preuve. La topologie, l'adressage et les ACL ne sont que des moyens au service de ces flux. Un projet est auditable quand chaque flux du cahier des charges possède une règle de configuration, une commande de vérification et une ligne de recette.

## 2. Les quatre domaines du SI

| Domaine | Éléments du projet | Commande d'audit |
|---|---|---|
| Accès | VLAN 10 direction, VLAN 20 administration, VLAN 30 DMZ, VLAN 40 agence | `show vlan brief`, `show interfaces trunk` |
| Routage | OSPF area 0 sur le WAN, routes statiques via tunnel | `show ip route`, `show ip ospf neighbor` |
| Sécurité | ACL inter-VLAN, SSH filtré, IPsec GRE, exemption NAT | `show access-lists`, `show crypto ipsec sa`, `show ip nat translations` |
| Services | DHCP IOS, DNS/HTTP PT, NTP, syslog, SNMP | `show ip dhcp binding`, `show logging`, `show ntp status` |

⚠️ Une ACL qui filtre mal ne se voit pas dans `show ip route` : l'audit doit toujours croiser au moins trois familles de commandes.

## 3. Conception par flux

1. **Flux utilisateurs → DMZ** : HTTP et DNS autorisés, adresses distribuées par DHCP.
2. **Flux utilisateurs → administration** : interdits ; c'est la règle de sécurité la plus importante du projet.
3. **Flux administration → équipements** : SSH autorisé uniquement depuis le VLAN 20, via `access-class`.
4. **Flux siège ↔ agence** : tunnel GRE chiffré, sans traduction NAT.
5. **Flux LAN → Internet simulé** : PAT sur l'interface WAN, uniquement pour les réseaux autorisés.
6. **Flux équipements → serveur de supervision** : syslog UDP, SNMP lecture seule, NTP vers le routeur ISP.

Chaque flux est représenté par une ligne du tableau de recette avec une source, une destination, un protocole, un résultat attendu et une sortie `show` à joindre.

## 4. Principes de sécurisation retenus

- **Moindre privilège** : une ACL refuse d'abord ce qui n'est pas nécessaire, puis autorise explicitement le reste.
- **DMZ** : les serveurs accessibles depuis l'intérieur sont dans un VLAN distinct des postes, ce qui limite le mouvement latéral.
- **Gestion hors bande logique** : seul le VLAN 20 peut administrer les routeurs ; le VLAN 10 ne voit même pas le port SSH.
- **Chiffrement des flux inter-sites** : GRE transporte, IPsec protège ; la liste d'intérêt ne correspond qu'au GRE entre loopbacks.
- **Exemption NAT** : le trafic inter-sites garde ses adresses privées ; la route-map utilise une séquence `deny` pour l'exclure.
- **Horodatage unique** : `ntp master` côté ISP et `ntp server` côté entreprise rendent les logs corrélables.

## 5. Audit de configuration

L'audit ne consiste pas à recopier la configuration : il consiste à confronter **l'intention** (cahier des charges), **la configuration réelle** (`show running-config`) et **l'état observé** (`show ip route`, `show access-lists`, `show ip nat translations`).

| Étape | Question posée | Preuve |
|---|---|---|
| Inventaire | Les équipements et interfaces correspondent-ils au schéma ? | `show ip interface brief`, `show vlan brief` |
| Adressage | Aucun réseau n'est-il omis ou superposé ? | Plan d'adressage comparé aux interfaces |
| Routage | Les routes attendues sont-elles installées ? | `show ip route` et `show ip ospf neighbor` |
| Sécurité | Les refus sont-ils effectifs et les compteurs cohérents ? | `show access-lists` avant/après test |
| Services | DHCP, DNS, HTTP, NTP, syslog répondent-ils ? | `show ip dhcp binding`, test PT, `show logging` |
| Restauration | La configuration survit-elle au rechargement ? | `show startup-config` |

⚠️ Un audit qui ne teste que les flux autorisés est incomplet : il doit aussi démontrer qu'un flux interdit échoue **et** que le compteur d'ACL correspondant s'incrémente.

## 6. Rapport et soutenance

Le rapport suit l'ordre : contexte, conception, déploiement, recette, audit, écarts, recommandations. La soutenance vérifie que l'étudiant explique ses choix, pas qu'il récite des commandes. Les attendus détaillés sont dans [corrections.md](../exercices/corrections.md), mais aucun script de déploiement n'est fourni : c'est un projet autonome.
