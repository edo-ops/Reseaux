# 28. Fonctionnement détaillé — conduite du projet OSPF/DHCP/NAT/ACL

## 1. Conduite de projet en cinq phases

| Phase | Livrable | Validation |
|---|---|---|
| 1. Analyse | Cahier des charges reformulé, contraintes | Chaque exigence a un test associé |
| 2. Conception | Topologie, plan d'adressage, stratégie de filtrage | Aucune adresse dupliquée, aucun VLAN oublié |
| 3. Déploiement | Configurations IOS et objets Packet Tracer | `show running-config` relu à voix haute |
| 4. Recette | Tableau de tests d'acceptation | Chaque test est « réussi » ou « échec + cause » |
| 5. Documentation | Schémas, configs commentées, rapport | Un tiers peut reconstruire le réseau |

## 2. Traduire le besoin en choix IOS

Deux populations isolées avec des règles différentes se traduisent par deux VLAN, un trunk, un routeur et une ACL ; une seule adresse publique se traduit par PAT.

```cisco
SW1(config)# vlan 10
SW1(config)# vlan 20
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk allowed vlan 10,20
```

## 3. Le routeur, pivot de l'architecture

Une seule interface physique, plusieurs sous-interfaces logiques : chaque sous-interface est une passerelle et un domaine de diffusion.

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# no ip address
R1(config-if)# no shutdown
R1(config)# interface GigabitEthernet0/0.10
R1(config-subif)# encapsulation dot1Q 10
R1(config-subif)# ip address 192.168.10.1 255.255.255.0
R1(config-subif)# ip nat inside
```

⚠️ Une sous-interface ne monte que si l'interface physique est active **et** si le trunk autorise son VLAN.

## 4. Distribution des adresses

```cisco
R1(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.99
R1(config)# ip dhcp pool VLAN10
R1(dhcp-config)# network 192.168.10.0 255.255.255.0
R1(dhcp-config)# default-router 192.168.10.1
R1(dhcp-config)# dns-server 192.168.10.53
R1(dhcp-config)# domain-name entreprise.local
```

Sur le PC Packet Tracer, le mode DHCP remplace la saisie manuelle. Vérification réseau : `show ip dhcp binding` ; vérification poste : `ipconfig /all` doit afficher passerelle et DNS fournis.

## 5. Routage, traduction et filtrage

```cisco
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# passive-interface GigabitEthernet0/0.10
R1(config-router)# network 10.0.0.0 0.0.0.3 area 0
R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
R1(config-router)# network 192.168.20.0 0.0.0.255 area 0
R1(config-router)# default-information originate
R1(config)# ip route 0.0.0.0 0.0.0.0 10.0.0.2
R1(config)# ip nat inside source list 1 interface GigabitEthernet0/1 overload
R1(config)# access-list 101 deny tcp 192.168.20.0 0.0.0.255 host 192.168.10.80 eq 80
R1(config)# access-list 101 permit ip any any
R1(config)# interface GigabitEthernet0/0.20
R1(config-subif)# ip access-group 101 out
```

`passive-interface` annonce le réseau sans envoyer de Hello OSPF sur un segment d'utilisateurs. La route par défaut locale est redistribuée aux voisins avec `default-information originate`.

## 6. Observer, mesurer, corriger

Les sorties à comparer sont `show ip ospf neighbor`, `show ip nat translations` et `show access-lists 101`.

⚠️ Ne jamais corriger à l'aveugle : relever le `show`, identifier la couche fautive (2, 3 ou 4-7), appliquer **une seule** modification, puis refaire exactement le même test.

Un commentaire `!` par bloc fonctionnel, une `description` par interface, un tableau d'adressage et un tableau de recette rendent le projet auditable. La documentation compte dans la note au même titre que la connectivité.
