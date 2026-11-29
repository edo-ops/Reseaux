# Vérification du TP final — commandes IOS

Aucun script shell n'est nécessaire : dans Packet Tracer, recopiez ces commandes dans le **CLI** de chaque équipement. Cochez chaque ligne et comparez avec le résultat attendu. Les sections négatives sont aussi importantes que les autres : elles prouvent que les services internes ne fuient pas vers le WAN.

## R1 — Routeur du site principal

| Commande | Résultat attendu |
|---|---|
| `show ip interface brief` | `g0/0`, `g0/1.10`, `g0/1.20`, `Tunnel0` en `up/up` |
| `show vlan brief` (sur SW1) | VLAN 10 et 20 nommés, `f0/2` en 10, `f0/3` en 20 |
| `show ip dhcp pool` | Pool `VLAN10`, réseau `192.168.10.0`, DNS `192.168.20.10` |
| `show ip dhcp binding` | Une entrée pour `PC-user` dans `.100-.200` |
| `show interfaces tunnel 0` | `Tunnel0 is up, line protocol is up`, source `192.0.2.1`, destination `198.51.100.1` |
| `ping 10.9.0.2` | 5 succès sur 5 |
| `show crypto isakmp sa` | État `QM_IDLE` après le ping |
| `show crypto ipsec sa` | `#pkts encaps` et `#pkts decaps` qui augmentent |
| `show ip ospf neighbor` | Voisin `2.2.2.2`, état `FULL` |
| `show ip route ospf` | Routes `O 192.168.30.0/24` via `10.9.0.2` |
| `show ip nat translations` | Traduction PAT vers `192.0.2.1` pour Internet, **aucune** vers `192.168.30.x` |
| `show access-lists OUTSIDE-IN` | Compteurs croissants sur UDP 500/ESP/GRE, `deny` pour le reste |
| `show ip ssh` | `SSH version 2`, authentification par nom d'utilisateur |
| `show running-config \| section crypto` | Crypto map appliquée sur `g0/0` |

⚠️ Dans Packet Tracer, le filtre IOS utilise `|` (tapez `show running-config | section crypto` dans le CLI). Le `\|` ci-dessus sert uniquement à ne pas casser le tableau Markdown.

## R2 — Routeur du site B

| Commande | Résultat attendu |
|---|---|
| `show ip interface brief` | `g0/0` (`198.51.100.1`) et `g0/1` (`192.168.30.1`) en `up/up` |
| `show ip helper-address` ou `show running-config \| include helper` | `ip helper-address 192.168.20.10` sous `g0/1` |
| `show ip dhcp binding` | Bail appris du serveur PT (si le serveur tient les baux) ou `PC-antenne` en `.100-.200` |
| `show interfaces tunnel 0` | `10.9.0.2`, source `198.51.100.1`, destination `192.0.2.1` |
| `show ip ospf neighbor` | Voisin `1.1.1.1` en `FULL` |
| `show ip route ospf` | Routes `O 192.168.10.0/24` et `O 192.168.20.0/24` |
| `show ip nat translations` | PAT pour Internet, pas de traduction vers le site A |
| `show crypto ipsec sa` | SA actives avec `192.0.2.1` |

## SW1 — Commutation et sécurité L2

| Commande | Résultat attendu |
|---|---|
| `show vlan brief` | VLAN 10/20 présents et ports assignés |
| `show interfaces trunk` | `f0/1` trunk, allowed VLAN `10,20` |
| `show spanning-tree` | `f0/1` en `FWD`, portfast actif sur `f0/2` et `f0/3` |
| `show mac address-table dynamic` | MAC de `PC-user` dans le VLAN 10, MAC du serveur dans le VLAN 20 |
| `show ip dhcp snooping` | Snooping actif sur 10,20 ; `f0/1` marqué `trusted` |
| `show ip arp inspection` | DAI actif sur 10,20 |
| `show port-security interface f0/2` | `Port Security: Enabled`, maximum 2, violation `restrict`, 0 violation |

## Postes et serveur

| Depuis | Action | Résultat attendu |
|---|---|---|
| `PC-user` | `ipconfig /all` | IP `192.168.10.x`, passerelle `.1`, DNS `192.168.20.10` |
| `PC-user` | `ping 192.168.20.10` | 4 succès sur 4 |
| `PC-user` | `nslookup srv.siege.lan` | `192.168.20.10` |
| `PC-user` | navigateur `http://www.siege.lan` | Page HTTP du serveur PT |
| `PC-user` | `ping 192.168.30.100` | 4 succès via le tunnel |
| `PC-user` | `ping 8.8.8.8` | 4 succès via le NAT de R1 |
| `PC-antenne` | `ipconfig /all` | IP `192.168.30.100-200`, passerelle `.1` |
| `PC-antenne` | `ping 192.168.20.10` | 4 succès via le tunnel |
| Serveur | onglet Services → DNS/DHCP/NTP/HTTP/FTP | Services actifs, enregistrements présents |

## Tests négatifs depuis le WAN

Depuis la **PC externe** (`203.0.113.10/24`, passerelle `203.0.113.1`) ou depuis l'ISP :

| Test | Résultat attendu | Pourquoi |
|---|---|---|
| `ping 192.168.20.10` | échec | ACL `OUTSIDE-IN` + pas de route publique vers le LAN |
| `ping 192.168.10.100` | échec | idem |
| Tentative d'obtention DHCP | échec | UDP 67/68 non autorisé depuis le WAN |
| `http://192.0.2.1:8080` | **succès** | publication volontaire via NAT statique |
| `telnet 192.0.2.1` | échec | `transport input ssh` uniquement |
| `show crypto isakmp sa` sur R1 | `QM_IDLE` | le VPN reste actif malgré l'ACL |

Si l'un de ces tests échoue « dans le mauvais sens » (service interne accessible depuis le WAN, ou VPN coupé), reportez-vous au tableau de dépannage du chapitre 26 et vérifiez en premier l'ordre des lignes de l'ACL `OUTSIDE-IN` et celles de `NAT-EXEMPT`.

---

[← 26. TP final](26-tp-final.md) · [Sommaire](../README.md)
