# 30. Corrigés détaillés — attendus d'audit du projet final

Ces corrigés sont volontairement rédigés comme un **référentiel d'attendus** : ils décrivent ce que l'audit doit constater et pourquoi, sans donner de procédure de déploiement pas-à-pas.

## Exercice 1 — Matrice des flux

1. **VLAN 10 → HTTP DMZ** : autorisé. Règle sur `R-SIEGE`, sous-interface `Gi0/0.10` ; preuve : test HTTP réussi et `show access-lists 110` avec compteur de `permit` qui progresse.
2. **VLAN 10 → VLAN 20** : refusé par l'ACL 110, first-match `deny ip 192.168.10.0 0.0.0.255 192.168.20.0 0.0.0.255` ; preuve : ping infructueux + compteur de la ligne `deny` qui s'incrémente.
3. **VLAN 20 → SSH du siège** : autorisé par ACL 130 sur `line vty 0 4` ; preuve : session SSH ouverte depuis `192.168.20.10` et `show access-lists 130` avec correspondance.
4. **VLAN 40 → DNS DMZ** : autorisé mais **sans NAT**, car la destination `192.168.30.0/24` est exclue de la traduction par l'ACL 111/route-map `deny 10` de R-AGENCE ; preuve : requête DNS réussie depuis l'agence et absence de traduction pour ce flux.
5. **VLAN 30 → Internet simulé** : refusé implicitement : la DMZ est `ip nat inside` mais aucune séquence `permit` de l'ACL 112 ne la liste ; preuve : absence de traduction et échec du ping vers `203.0.113.1` depuis le serveur DMZ.

Une matrice correcte mentionne toujours le sens d'application de l'ACL (entrée/sortie et interface) : une règle existante mais appliquée sur la mauvaise sous-interface ne protège rien.

## Exercice 2 — Plan d'adressage

1. Aligner le troisième octet sur l'identifiant VLAN (10 → `192.168.10.0/24`) n'est pas une obligation protocolaire : c'est une convention de lisibilité qui réduit les erreurs humaines lors de l'audit et de la recette.
2. Attendus : passerelles en `.1`, serveurs en adresses statiques réservées (`.53`, `.80`, `.50`), pools DHCP à partir de `.100`, WAN `/30` pour deux équipements seulement, loopbacks `/32` annoncées seules en OSPF, tunnel `/30` distinct du WAN, `203.0.113.1/32` sur la loopback du routeur ISP.
3. Erreurs typiques détectables à la relecture : deux interfaces avec la même adresse ; un VLAN oublié du trunk ; un lien WAN configuré en `/24` au lieu de `/30` ; une passerelle hors du réseau annoncé dans le pool DHCP ; une adresse de serveur incluse dans la plage DHCP.

Un plan est correct si une tierce personne peut retrouver, pour chaque adresse vue dans un `show ip interface brief`, le VLAN, l'équipement et le rôle correspondants sans poser de question.

## Exercice 3 — Routage et tunnel

La cause est un détournement du trafic : OSPF annonce les LAN, donc `show ip route` contient des routes `O` vers les VLAN distants via le WAN clair. Ces routes sont préférées aux routes statiques via Tunnel0 (ou rendent ces dernières inutiles). Le paquet GRE n'est jamais encapsulé : la liste d'intérêt `permit gre ...` ne correspond à rien, d'où des compteurs IPsec à zéro. Comme le paquet sort sur `Gi0/1` en clair, la route-map NAT le traduit : `show ip nat translations` affiche une entrée inter-sites.

Après correction, `show ip route` doit afficher : les loopbacks distantes et les liens WAN en routes `O` via `R-ISP` ; les LAN distants (`192.168.40.0/24` côté siège, `192.168.10/20/30.0/24` côté agence) en routes `S` via `192.168.100.2` ou `192.168.100.1` ; aucune route `O` vers un LAN.

Méthode d'audit : lancer le ping inter-sites puis enchaîner `show ip route` (choix du next-hop tunnel), `show crypto ipsec sa` (compteurs `encaps`/`decaps` croissants) et `show ip nat translations` (aucune entrée pour la paire d'adresses privées). Les trois preuves doivent être cohérentes entre elles ; une seule suffit à conclure à un écart.

## Exercice 4 — Audit de sécurité

Vérifications : (a) l'ACL est-elle réellement appliquée ? `show ip interface GigabitEthernet0/0.10` doit indiquer l'ACL en entrée ; (b) l'ordre des lignes est-il conforme ? `show access-lists 110` doit placer le `deny` inter-VLAN avant le `permit ... any` ; (c) l'accès distant est-il filtré ? `show running-config | section line vty` doit afficher `access-class 130 in` et `transport input ssh`. Une quatrième vérification porte sur les compteurs : une ACL jamais traversée peut être correcte mais inopérante.

Une règle **configurée** existe dans la configuration ; une règle **appliquée** est liée à une interface et à un sens ; une règle **effective** est traversée par des paquets, ce que prouvent ses compteurs après un test. Les trois niveaux doivent être examinés.

Recommandations sans nouvel équipement : remplacer le `permit ip ... any` par des permissions plus fines par destination (DMZ, Internet, tunnel) ; ajouter un `access-class` sur les VTY de l'agence avec la même plage d'administration ; désactiver le service HTTP du routeur ISP si seul le test PAT est nécessaire ; conserver `logging trap informational` pour tracer tout changement d'ACL.

## Exercice 5 — Rapport et recette

Plan attendu : 1. Contexte et exigences ; 2. Conception (topologie, adressage, matrice des flux) ; 3. Déploiement (étapes et difficultés) ; 4. Recette (tableau des tests, sorties) ; 5. Audit (écarts, gravité, recommandations) ; 6. Conclusion et limites. Un test négatif est indispensable parce qu'un réseau « qui répond » peut encore violer une exigence de sécurité : la preuve doit montrer que l'interdit est effectif et que le compteur correspondant a été traversé.

Ligne de recette attendue : « Source : PC direction `192.168.10.100` ; action : `ping 192.168.20.10` ; attendu : échec ; preuve : `show access-lists 110` — ligne `deny ip 192.168.10.0/24 192.168.20.0/24` avec 4 matches après 4 ping ».

Recommandations classées : **bloquante** — retirer les annonces OSPF des LAN pour restaurer le chemin chiffré ; **dégradation** — ajouter un `access-class` sur les VTY de l'agence ; **cosmétique** — renseigner les `description` d'interface manquantes et dater les captures de recette. L'impact métier va de la fuite de trafic inter-sites (bloquante) à une simple perte de temps au diagnostic (cosmétique).
