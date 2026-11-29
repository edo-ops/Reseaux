# 29. Fonctionnement détaillé — déployer et recetter le multisite

## 1. Méthode en six phases

| Phase | Action clé | Sortie de contrôle |
|---|---|---|
| 1. Cahier des charges | Identifier LAN A, LAN B, WAN, flux inter-sites | Plan des flux dressé |
| 2. Adressage | Loopbacks, WAN `/30`, tunnels, IP HSRP | Tableau sans conflit |
| 3. WAN et OSPF | Annoncer uniquement loopbacks et liens WAN | `show ip ospf neighbor` |
| 4. Redondance et tunnel | HSRP sur le site A, GRE/IPsec vers le site B | `show standby brief`, `show crypto ipsec sa` |
| 5. NAT et supervision | Route-map d'exemption, NTP, syslog, SNMP | `show ip nat translations`, `show logging` |
| 6. Recette | Bascule, ping inter-sites, lecture SNMP | Tableau de tests signé |

⚠️ Les LAN ne sont **pas** annoncés dans OSPF : sinon le trafic inter-sites emprunterait le WAN clair au lieu du tunnel chiffré. Les routes vers les LAN distants sont des routes statiques via l'interface Tunnel. Chaque routeur annonce sa loopback et ses liens `/30` vers le routeur ISP, qui redistribue `203.0.113.1/32` (Internet simulé).

## 2. Socle OSPF

```cisco
R-A1(config)# interface Loopback0
R-A1(config-if)# ip address 10.0.0.1 255.255.255.255
R-A1(config)# router ospf 1
R-A1(config-router)# no passive-interface GigabitEthernet0/1
R-A1(config-router)# network 10.0.0.1 0.0.0.0 area 0
R-A1(config-router)# network 172.16.1.0 0.0.0.3 area 0
```

## 3. HSRP sur le site principal

```cisco
R-A1(config)# interface GigabitEthernet0/0
R-A1(config-if)# ip address 192.168.10.1 255.255.255.0
R-A1(config-if)# standby 10 ip 192.168.10.254
R-A1(config-if)# standby 10 priority 110
R-A1(config-if)# standby 10 preempt
R-A1(config-if)# standby 10 track GigabitEthernet0/1 30
```

Si `Gi0/1` de R-A1 tombe, sa priorité passe de 110 à 80 : R-A2 (100) devient active et répond à l'ARP de la passerelle virtuelle. Le test de bascule utilise `show standby brief` avant et après `shutdown` du WAN.

## 4. Tunnel GRE et IPsec

```cisco
R-A1(config)# interface Tunnel0
R-A1(config-if)# ip address 192.168.100.1 255.255.255.252
R-A1(config-if)# tunnel source Loopback0
R-A1(config-if)# tunnel destination 10.0.0.3
R-A1(config)# access-list 110 permit gre host 10.0.0.1 host 10.0.0.3
R-A1(config)# crypto isakmp policy 10
R-A1(config-isakmp)# encr aes
R-A1(config-isakmp)# authentication pre-share
R-A1(config)# crypto isakmp key CISCO123 address 10.0.0.3
R-A1(config)# crypto ipsec transform-set TS-AES-SHA esp-aes esp-sha-hmac
R-A1(config)# crypto map CMAP-A 10 ipsec-isakmp
R-A1(config-crypto-map)# set peer 10.0.0.3
R-A1(config-crypto-map)# set transform-set TS-AES-SHA
R-A1(config-crypto-map)# match address 110
R-A1(config)# interface GigabitEthernet0/1
R-A1(config-if)# crypto map CMAP-A
```

## 5. NAT exempté et supervision

```cisco
R-A1(config)# access-list 111 permit ip 192.168.10.0 0.0.0.255 192.168.20.0 0.0.0.255
R-A1(config)# access-list 112 permit ip any any
R-A1(config)# route-map NAT-EXEMPT deny 10
R-A1(config-route-map)# match address 111
R-A1(config)# route-map NAT-EXEMPT permit 20
R-A1(config-route-map)# match address 112
R-A1(config)# ip nat inside source route-map NAT-EXEMPT interface GigabitEthernet0/1 overload
```

La liste d'intérêt décrit le GRE entre loopbacks, pas les ping des PC ; le tunnel reste `up/up` tant que la loopback source est joignable par OSPF. La supervision se complète avec `logging host 192.168.20.50`, `snmp-server community RO-SNMP RO` et `ntp server 10.0.0.9`. ⚠️ Dans une route-map NAT, `deny` signifie « ne pas traduire » : la séquence 10 protège le trafic inter-sites.

La recette se déroule en trois gestes.

1. **Bascule** : noter `show standby brief`, `shutdown` de `Gi0/1` sur R-A1, renoter, puis `no shutdown` et attendre le preempt.
2. **Chiffrement** : ping de `192.168.20.10` depuis PC-A, puis `show crypto isakmp sa` (`QM_IDLE`) et `show crypto ipsec sa` (`encaps`/`decaps` qui progressent).
3. **Supervision** : `show logging` après un `shutdown`, lecture SNMP du serveur `192.168.20.50`, `show ntp status` (`synchronized`).
