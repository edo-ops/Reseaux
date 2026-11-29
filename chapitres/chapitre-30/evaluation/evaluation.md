# 30. Évaluation du projet final — grille sur 100 points

## 1. Grille de notation

| Critère | Points | Preuve attendue |
|---|---|---|
| Analyse et matrice des flux | 10 | Dix exigences reformulées, chacune avec décision et preuve |
| Plan d'adressage et topologie | 10 | VLAN, WAN, loopbacks, tunnel, serveurs sans conflit |
| Déploiement et services | 15 | Trunk, sous-interfaces, DHCP, DNS/HTTP PT opérationnels |
| Routage et tunnel chiffré | 15 | OSPF sans LAN, routes statiques via tunnel, SA IPsec active |
| Sécurité | 15 | ACL 110 et ACL 130 effectives, compteurs cohérents, NAT exempté |
| Recette fonctionnelle | 15 | Tests T1 à T14 dont au moins deux tests négatifs justifiés |
| Audit de configuration | 10 | `show running-config`, `show ip route`, `show access-lists` commentés |
| Rapport et soutenance | 10 | Écarts classés, recommandations, explication des choix |

⚠️ Un projet où le flux VLAN 10 → VLAN 20 est autorisé perd la totalité des 15 points de sécurité. Un projet où les LAN sont annoncés dans OSPF perd 10 points sur le routage et 5 sur l'audit.

Seuil de validation du projet final : **70/100** avec au moins 10/15 en sécurité et une recette contenant des tests négatifs.

## 2. Questions de soutenance avec corrigé

1. **Pourquoi la DMZ est-elle un VLAN séparé du VLAN 10 ?** Pour limiter le mouvement latéral : un poste de direction compromis n'est pas au même domaine de broadcast que les serveurs, et les flux vers la DMZ peuvent être filtrés précisément sur la sous-interface du routeur.
2. **Comment prouver que le VLAN 10 ne joint pas le VLAN 20 ?** Par un `ping` infructueux depuis un poste de direction vers `192.168.20.10` **et** par l'incrémentation du compteur de la ligne `deny` de l'ACL 110 dans `show access-lists`.
3. **Pourquoi l'ACL 110 est-elle en entrée sur `Gi0/0.10` ?** C'est le point d'entrée du trafic de direction dans le routeur : filtrer tôt évite de laisser des paquets indésirables traverser le routage, et le compteur correspond directement aux postes source.
4. **Que se passe-t-il si `permit ip 192.168.10.0 0.0.0.255 any` est placé avant le `deny` ?** L'ACL s'arrête à la première correspondance : tout le trafic du VLAN 10 est autorisé, y compris vers le VLAN 20. Le test négatif échoue et la sécurité est perdue.
5. **Pourquoi seules les adresses du VLAN 20 peuvent-elles administrer les routeurs ?** C'est le réseau d'administration dédié ; `access-class 130 in` sur les VTY limite l'accès SSH à cette plage, ce qui réduit la surface d'attaque même si le routage autorise d'atteindre l'interface du routeur.
6. **Pourquoi les LAN ne sont-ils pas annoncés dans OSPF ?** Pour que le trafic inter-sites emprunte obligatoirement le tunnel GRE/IPsec ; une annonce OSPF fournirait un chemin clair via le routeur ISP et court-circuiterait le chiffrement ainsi que l'exemption NAT.
7. **Quelle est la différence entre `show ip route` et `show ip route static` dans l'audit ?** La première affiche l'ensemble des routes installées et leurs origines ; la seconde isole les routes statiques, ce qui permet de vérifier immédiatement que les VLAN distants passent bien par l'adresse du tunnel.
8. **Comment vérifier que le trafic inter-sites n'est pas traduit ?** Pendant un ping de l'agence vers la direction, `show ip nat translations` sur R-AGENCE ne doit montrer aucune entrée `192.168.40.x → 172.16.1.1` pour la destination `192.168.10.x`, et `show crypto ipsec sa` doit montrer des compteurs croissants.
9. **Que prouve `show running-config` qu'une topologie ne prouve pas ?** La configuration réellement active : sens d'application des ACL, contenu des route-map NAT, présence de la crypto map sur l'interface WAN et service NTP/syslog. Le schéma ne montre que l'intention.
10. **Comment réagir à un écart d'audit classé « bloquant » ?** Isoler l'écart, ne modifier qu'une seule cause, refaire exactement le même test, vérifier les trois preuves (route, ACL, traduction), puis consigner l'avant/après dans le rapport avec la date et l'heure NTP.

## 3. Scénario de dépannage

**Symptôme.** Le PC de direction accède au serveur HTTP DMZ, mais le ping vers `192.168.20.10` réussit. `show access-lists 110` affiche la ligne `deny ip 192.168.10.0 0.0.0.255 192.168.20.0 0.0.0.255` avec 0 correspondance, tandis que la ligne `permit ip 192.168.10.0 0.0.0.255 any` affiche 12 correspondances.

**Corrigé attendu.** (a) La cause est l'ordre des lignes : le `permit ... any` précède le `deny`, donc le trafic vers le VLAN 20 correspond d'abord au `permit` et n'est jamais refusé. Le compteur à zéro sur le `deny` confirme le diagnostic. (b) Vérifier l'ordre réel avec `show access-lists 110` et le sens d'application avec `show ip interface GigabitEthernet0/0.10` ; contrôler la numérotation des lignes dans `show running-config | section access-list 110`. (c) Recréer l'ACL avec le `deny` en première ligne, appliquer à nouveau sur la sous-interface, puis refaire le ping : il doit échouer et le compteur `deny` doit s'incrémenter. L'audit doit mentionner l'écart comme **bloquant** car une exigence de sécurité du cahier des charges n'était pas respectée malgré un réseau fonctionnel.
