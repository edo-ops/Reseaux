# 30 — TP-01 : plan d'adressage

## 1. VLAN et pools DHCP

| VLAN | Nom | Réseau \| masque | Passerelle | Mode d'attribution | Plage DHCP |
|---|---|---|---|---|---|
| 10 | Direction | `192.168.10.0/24` \| `255.255.255.0` | `192.168.10.1` | DHCP IOS | `.100` à `.200` |
| 20 | Administration | `192.168.20.0/24` \| `255.255.255.0` | `192.168.20.1` | Statique | — |
| 30 | DMZ | `192.168.30.0/24` \| `255.255.255.0` | `192.168.30.1` | Statique | — |
| 40 | Agence | `192.168.40.0/24` \| `255.255.255.0` | `192.168.40.1` | DHCP IOS | `.100` à `.200` |

Options communes des pools : `dns-server 192.168.30.53`, `domain-name entreprise.local`, `lease 7`. Les exclusions `.1` à `.99` sont configurées sur les deux routeurs DHCP.

## 2. Équipements et services

| Équipement | Adresse \| masque | Passerelle | Remarque |
|---|---|---|---|
| `R-SIEGE Gi0/0.10` | `192.168.10.1/24` | — | ACL 110 en entrée, NAT inside |
| `R-SIEGE Gi0/0.20` | `192.168.20.1/24` | — | Réseau d'administration |
| `R-SIEGE Gi0/0.30` | `192.168.30.1/24` | — | DMZ, NAT inside mais non traduite |
| `R-SIEGE Gi0/1` | `172.16.0.1/30` | — | WAN, NAT outside, crypto map |
| `R-SIEGE Loopback0` | `10.0.0.1/32` | — | Source GRE, router-id |
| `R-SIEGE Tunnel0` | `192.168.100.1/30` | — | Vers `192.168.100.2` |
| `R-AGENCE Gi0/0` | `192.168.40.1/24` | — | NAT inside |
| `R-AGENCE Gi0/1` | `172.16.1.1/30` | — | WAN, NAT outside, crypto map |
| `R-AGENCE Loopback0` | `10.0.0.2/32` | — | Destination GRE, router-id |
| `R-AGENCE Tunnel0` | `192.168.100.2/30` | — | Vers `192.168.100.1` |
| `R-ISP Gi0/0` / `Gi0/1` | `172.16.0.2/30` / `172.16.1.2/30` | — | Liens WAN OSPF |
| `R-ISP Loopback0` / `Loopback1` | `10.0.0.9/32` / `203.0.113.1/32` | — | NTP maître / Internet simulé |
| `PC direction` | DHCP → `192.168.10.100` | `.1` | Test HTTP et test d'interdiction |
| `PC administration` | `192.168.20.10/24` | `.1` | Test SSH |
| `Serveur DNS` | `192.168.30.53/24` | `.1` | Service DNS actif |
| `Serveur HTTP` | `192.168.30.80/24` | `.1` | Service HTTP actif, page personnalisée |
| `Serveur supervision` | `192.168.20.50/24` | `.1` | Syslog, SNMP |
| `PC agence` | DHCP → `192.168.40.100` | `.1` | Test inter-sites et PAT |

## 3. Routage attendu

| Routeur | Destination | Via | Type |
|---|---|---|---|
| `R-SIEGE` | `192.168.40.0/24` | `192.168.100.2` | Statique via tunnel |
| `R-AGENCE` | `192.168.10.0/24`, `192.168.20.0/24`, `192.168.30.0/24` | `192.168.100.1` | Statiques via tunnel |
| `R-SIEGE`, `R-AGENCE` | Loopbacks et liens WAN des pairs | `R-ISP` | OSPF area 0 |
| `R-SIEGE` | `0.0.0.0/0` | `172.16.0.2` | Statique par défaut |

Les LAN ne font l'objet d'aucune annonce OSPF : c'est une contrainte d'audit, pas un oubli de configuration.

## 4. Sécurité, NAT et supervision

| Élément | Contenu \| portée |
|---|---|
| ACL 110 | `deny ip 192.168.10.0/24 192.168.20.0/24`, puis `permit ip 192.168.10.0/24 any` ; appliquée sur `Gi0/0.10` en entrée |
| ACL 130 | `permit 192.168.20.0/24` ; `access-class 130 in` sur les VTY des deux routeurs d'entreprise |
| ACL 111 | `permit ip 192.168.10.0/24 192.168.40.0/24` — exemption NAT sur R-SIEGE |
| ACL 112 | `permit 192.168.10.0/24` et `permit 192.168.40.0/24` — PAT autorisé |
| ACL 120 / 121 | `permit gre host 10.0.0.1 host 10.0.0.2` et inverse — listes d'intérêt IPsec |
| Route-map NAT | `deny 10` sur ACL 111, `permit 20` sur ACL 112, appliquée à `Gi0/1` avec `overload` |
| IPsec | IKE AES/SHA/pre-share/group 2, `esp-aes esp-sha-hmac`, clé `CISCO123`, crypto map sur `Gi0/1` |
| Supervision | `logging host 192.168.20.50`, `snmp-server community RO-SNMP RO`, `ntp server 10.0.0.9`, `ntp master 3` sur R-ISP |

⚠️ La DMZ possède une passerelle et est déclarée `ip nat inside`, mais aucun pool ACL 112 ne l'autorise à sortir : elle reste joignable depuis l'intérieur sans initier de connexion vers Internet simulé.
