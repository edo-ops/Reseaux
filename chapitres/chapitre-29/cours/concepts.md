# 29. Concepts clés — redondance, tunnel chiffré et supervision

## 1. Les trois exigences d'un multisite

Un réseau multisite doit rester **joignable** (redondance), **privé** (tunnel chiffré) et **observable** (supervision). Ces trois propriétés s'implémentent séparément : HSRP agit sur la passerelle, GRE/IPsec agit sur le chemin des données, SNMP/syslog/NTP agit sur la connaissance de l'état du système.

## 2. Redondance de passerelle avec HSRP

| Notion | Rôle | Commande ou sortie IOS |
|---|---|---|
| Groupe HSRP | Ensemble de routeurs partageant une IP virtuelle | `standby 10 ip 192.168.10.254` |
| Routeur actif | Routeur qui répond aux ARP pour l'IP virtuelle | `show standby brief` \| `Active` |
| Routeur standby | Routeur prêt à prendre le relais | `show standby brief` \| `Standby` |
| Priorité | Critère d'élection, plus haute = active | `standby 10 priority 110` |
| Preempt | Reprise automatique du rôle après rétablissement | `standby 10 preempt` |
| Tracking | Baisse de priorité si l'interface WAN tombe | `standby 10 track Gi0/1 30` |
| Hello / Hold | Détection de la perte de l'actif (3 s / 10 s par défaut) | `show standby` |

Les postes gardent toujours la même passerelle `192.168.10.254` : la bascule est transparente pour eux, seul le routeur qui répond à l'ARP change.

## 3. Tunnel GRE et protection IPsec

GRE (`interface Tunnel0`) encapsule une trame IP dans un paquet IP : il transporte le trafic privé entre les loopbacks des routeurs, même si le réseau intermédiaire ne connaît pas les LAN. GRE seul n'est pas chiffré : IPsec s'y ajoute avec une liste d'intérêt (ACL `permit gre host ... host ...`), un `crypto isakmp policy`, un `transform-set` et une `crypto map` appliquée à l'interface physique de sortie.

```cisco
R-A1(config)# interface Tunnel0
R-A1(config-if)# tunnel source Loopback0
R-A1(config-if)# tunnel destination 10.0.0.3
R-A1(config)# crypto map CMAP-A 10 ipsec-isakmp
R-A1(config-crypto-map)# match address 110
R-A1(config-crypto-map)# set peer 10.0.0.3
```

⚠️ La liste d'intérêt décrit le trafic **GRE entre loopbacks**, pas les ping des PC. Chiffrer les ping directement demanderait de matcher les réseaux LAN et de monter des SA supplémentaires.

## 4. NAT avec exemption inter-sites

Sans précaution, un paquet `192.168.10.10 → 192.168.20.10` sort traduit vers le WAN, ce qui empêche le tunnel de le transporter correctement. Une route-map de NAT résout le problème : une séquence `deny` correspond au trafic inter-sites (donc **pas** de traduction), une séquence `permit` autorise le PAT pour Internet.

| Élément | Rôle |
|---|---|
| ACL 111 | `permit ip 192.168.10.0/24 192.168.20.0/24` — trafic à exempt de NAT |
| Route-map `NAT-EXEMPT` séquence 10 `deny` | Refuse la traduction pour ce trafic |
| ACL 112 | `permit ip any any` — tout le reste |
| Route-map séquence 20 `permit` | Applique le PAT sur le WAN |
| `ip nat inside source route-map ... overload` | Remplace la simple `access-list` quand plusieurs comportements coexistent |

## 5. Supervision

- **NTP** : `ntp server 10.0.0.9` sur les routeurs, `ntp master 3` sur le routeur ISP ; tous les horodatages de logs deviennent comparables.
- **Syslog** : `logging host 192.168.20.50` envoie les messages IOS au serveur PT ; `logging trap informational` fixe la verbosité.
- **SNMP** : `snmp-server community RO-SNMP RO` autorise une lecture distante des compteurs d'interface et de la table de routage.

⚠️ La sécurité de la supervision est à part entière : une communauté SNMP en lecture seule et des ACL sur les VTY limitent la surface d'administration aux réseaux autorisés.

## 6. Vérifier sans se tromper

`show standby brief` donne l'état HSRP, `show ip ospf neighbor` la contiguïté, `show interfaces tunnel 0` l'état du tunnel, `show crypto isakmp sa` et `show crypto ipsec sa` l'établissement des associations, `show ip nat translations` l'absence de traduction inter-sites et `show logging` la remontée des événements. Ces six sorties constituent le dossier de preuve du projet.
