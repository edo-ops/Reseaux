# 30. Fonctionnement détaillé — méthode de conduite et d'audit

## 1. Les cinq jalons du projet final

| Jalon | Décision attendue | Preuve de sortie |
|---|---|---|
| 1. Cadrage | Flux, contraintes, hypothèses Internet simulé | Cahier des charges annoté |
| 2. Conception | VLAN, sous-réseaux, WAN, tunnel, ACL | Plan d'adressage et schéma validés |
| 3. Déploiement | Configuration IOS sur routeurs et switchs | `show running-config` commenté |
| 4. Recette | Tests positifs et négatifs | Tableau signé avec sorties |
| 5. Audit | Écarts entre intention et réalité | Rapport d'audit et soutenance |

⚠️ Le projet est autonome : les commandes ci-dessous illustrent la **méthode**, pas une procédure à recopier. Chaque bloc doit être adapté au plan d'adressage conçu par l'étudiant. Pour chaque exigence, écrire une phrase du type « Depuis X, vers Y, protocole Z doit être (autorisé \| refusé) ; preuve : commande show ». Un cahier des charges sans preuve n'est pas vérifiable.

## 2. Concevoir les services

```cisco
R-SIEGE(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.99
R-SIEGE(config)# ip dhcp pool VLAN10
R-SIEGE(dhcp-config)# network 192.168.10.0 255.255.255.0
R-SIEGE(dhcp-config)# default-router 192.168.10.1
R-SIEGE(dhcp-config)# dns-server 192.168.30.53
R-SIEGE(dhcp-config)# domain-name entreprise.local
```

Le DNS et le serveur HTTP sont en DMZ : la passerelle `192.168.30.1` et les ACL doivent autoriser les flux VLAN 10 vers cette DMZ sans autoriser l'inverse.

## 3. Sécuriser par intention

```cisco
R-SIEGE(config)# access-list 110 deny ip 192.168.10.0 0.0.0.255 192.168.20.0 0.0.0.255
R-SIEGE(config)# access-list 110 permit ip 192.168.10.0 0.0.0.255 any
R-SIEGE(config)# interface GigabitEthernet0/0.10
R-SIEGE(config-subif)# ip access-group 110 in
R-SIEGE(config)# access-list 130 permit 192.168.20.0 0.0.0.255
R-SIEGE(config)# line vty 0 4
R-SIEGE(config-line)# transport input ssh
R-SIEGE(config-line)# access-class 130 in
```

La première ligne de l'ACL 110 traduit l'exigence de sécurité ; la seconde évite le `deny any` implicite. L'ACL 130 sur les VTY est le second verrou : même si un flux vers le routeur existe, seul le VLAN 20 peut ouvrir une session SSH.

## 4. Relier les sites sans contourner la sécurité

```cisco
R-SIEGE(config)# interface Tunnel0
R-SIEGE(config-if)# ip address 192.168.100.1 255.255.255.252
R-SIEGE(config-if)# tunnel source Loopback0
R-SIEGE(config-if)# tunnel destination 10.0.0.2
R-SIEGE(config)# access-list 111 permit ip 192.168.10.0 0.0.0.255 192.168.40.0 0.0.0.255
R-SIEGE(config)# route-map NAT-EXEMPT deny 10
R-SIEGE(config-route-map)# match address 111
R-SIEGE(config)# route-map NAT-EXEMPT permit 20
R-SIEGE(config)# ip nat inside source route-map NAT-EXEMPT interface GigabitEthernet0/1 overload
R-SIEGE(config)# ip route 192.168.40.0 255.255.255.0 192.168.100.2
```

Les LAN ne sont pas annoncés dans OSPF : la route statique via le tunnel garantit que le trafic inter-sites est chiffré et non traduit.

## 5. Conduire l'audit

```cisco
R-SIEGE# show running-config
R-SIEGE# show ip interface brief
R-SIEGE# show ip route
R-SIEGE# show ip route static
R-SIEGE# show ip ospf neighbor
R-SIEGE# show access-lists
R-SIEGE# show ip nat translations
R-SIEGE# show crypto ipsec sa
R-SIEGE# show logging
```

Méthode : lire la sortie, la comparer au plan, noter l'écart, classer sa gravité (bloquante / dégradation / cosmétique), proposer une correction sans l'appliquer aveuglément, puis relancer le test.

## 6. Restituer

Le rapport contient un tableau des flux, un tableau de recette, un tableau d'audit et des recommandations datées. La soutenance porte sur trois décisions : pourquoi la DMZ est séparée, pourquoi les LAN ne sont pas dans OSPF, et comment la règle « VLAN 10 ne peut pas joindre VLAN 20 » est prouvée.
