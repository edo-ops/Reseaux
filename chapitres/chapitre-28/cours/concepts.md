# 28. Concepts clés — synthèse des briques d'un réseau d'entreprise

## 1. Pourquoi un projet de synthèse

Un réseau d'entreprise n'est pas une suite d'exercices isolés : chaque choix (VLAN, adressage, routage, traduction, filtrage) contraint les suivants. La démarche suit quatre étapes : **exprimer le besoin**, **concevoir**, **déployer**, **recetter**. Un projet est terminé seulement quand la documentation permet à un collègue de reprendre le système sans demander d'explication orale.

## 2. Les briques mobilisées

| Brique | Rôle dans le projet | Commande IOS de référence |
|---|---|---|
| VLAN 10 et 20 | Séparer les utilisateurs des invités en couche 2 | `show vlan brief` |
| Trunk 802.1Q | Transporter plusieurs VLAN sur un seul lien switch-routeur | `show interfaces trunk` |
| Sous-interfaces Gi0/0.10 et .20 | Router entre les VLAN (router-on-a-stick) | `show ip interface brief` |
| DHCP IOS | Distribuer adresse, passerelle et serveur DNS | `show ip dhcp pool` \| `show ip dhcp binding` |
| Serveur DNS PT | Résoudre `www.entreprise.local` vers 192.168.10.80 | `show hosts` sur le PC |
| OSPF 1 | Annoncer les réseaux et apprendre le chemin vers Internet | `show ip ospf neighbor` \| `show ip route ospf` |
| NAT/PAT | Partager l'adresse WAN unique pour sortir vers 203.0.113.1 | `show ip nat translations` \| `show ip nat statistics` |
| ACL 101 | Interdire aux invités l'accès HTTP au serveur interne | `show access-lists 101` |
| Documentation | Reproduire, expliquer, auditer | `show running-config` |

## 3. Règles de conception

- Un VLAN correspond à un **domaine de broadcast** : le trunk ne transporte que les VLAN nécessaires (`switchport trunk allowed vlan 10,20`).
- L'interface physique vers le trunk n'a **pas d'adresse IP** : seules les sous-interfaces en portent une, avec `encapsulation dot1Q <vlan>`.
- La passerelle par défaut des PC est l'adresse de la sous-interface : 192.168.10.1 pour le VLAN 10, 192.168.20.1 pour le VLAN 20.
- Le pool DHCP exclut les adresses réservées (passerelles, serveurs, imprimantes) avec `ip dhcp excluded-address`.
- OSPF annonce les réseaux connectés ; la route par défaut est soit apprise du routeur ISP, soit générée avec `default-information originate`.
- Le NAT s'applique sur des interfaces `ip nat inside` (LAN) et `ip nat outside` (WAN) ; l'ACL de traduction liste **uniquement** les réseaux autorisés à sortir.
- Une ACL standard se place près de la cible, une ACL étendue près de la source ; ici ACL 101 est placée en sortie de la sous-interface VLAN 20.

## 4. Méthode de vérification

1. Couche 2 : `show vlan brief`, `show interfaces trunk`, `show interfaces status`.
2. Couche 3 locale : `show ip interface brief`, `ping` de la passerelle depuis chaque PC.
3. Service : ping du serveur DNS, `nslookup` depuis l'invite de commande du PC, test HTTP.
4. Routage : `show ip route`, `show ip ospf neighbor`, traceroute Packet Tracer du PC vers le VLAN 20.
5. Traduction et filtrage : `show ip nat translations`, `show access-lists`, comparaison des résultats PC1 et PC2.

⚠️ **Piège 1** — Oublier `no shutdown` sur l'interface physique du trunk : les sous-interfaces restent `down/down` et aucun DHCP ne fonctionne.

⚠️ **Piège 2** — Mettre `ip nat inside` sur l'interface physique Gi0/0 au lieu des sous-interfaces : la traduction ne s'applique pas aux flux inter-VLAN.

⚠️ **Piège 3** — L'ACL de NAT qui oublie le VLAN 20 : les invités ne peuvent pas sortir, alors que le test « HTTP interdit » porte uniquement sur le serveur interne.

⚠️ **Piège 4** — Confondre le DNS du serveur PT (192.168.10.53) et la passerelle : un PC qui utilise 192.168.10.1 comme DNS n'aura pas de résolution de noms.

⚠️ **Piège 5** — Ne pas sauvegarder : sans `copy running-config startup-config`, redémarrer Packet Tracer efface tout le travail.

## 5. Livrables attendus

La note finale ne dépend pas seulement du `ping` : elle mesure la qualité de la démarche, la cohérence du plan d'adressage, la lisibilité des configurations (`description`, commentaires `!`), la complétude des tests et la clarté du rapport de recette.
