# 20. VPN GRE et IPsec site-à-site — fonctionnement

## 1. Création du tunnel GRE

Le trafic destiné au LAN distant est routé vers `Tunnel0`. IOS ajoute un en-tête GRE puis un en-tête IP externe avant de confier le paquet à l'interface physique vers le réseau intermédiaire.

```cisco
R1(config)# interface Tunnel0
R1(config-if)# ip address 172.16.12.1 255.255.255.252
R1(config-if)# tunnel source 203.0.113.1
R1(config-if)# tunnel destination 198.51.100.2
R1(config-if)# tunnel mode gre ip
```

Le pair R2 utilise `172.16.12.2`, source `198.51.100.2` et destination `203.0.113.1`. ⚠️ L'état `up/up` du tunnel ne signifie pas que les données sont chiffrées : IPsec agit ensuite sur le paquet GRE sortant.

## 2. Négociation de la phase 1 ISAKMP

La politique est identifiée par un numéro ; le pair choisit la première politique compatible. La clé prépartagée est associée à l'adresse publique du pair.

```cisco
R1(config)# crypto isakmp policy 10
R1(config-isakmp)# encr aes
R1(config-isakmp)# hash sha
R1(config-isakmp)# authentication pre-share
R1(config-isakmp)# group 2
R1(config-isakmp)# lifetime 3600
R1(config)# crypto isakmp key CISCO-VPN-2026 address 198.51.100.2
```

Sur R2, la clé est identique et le pair est `203.0.113.1`. La phase 1 négocie une SA bidirectionnelle lue avec `show crypto isakmp sa`.

## 3. Phase 2, ACL intéressante et crypto map

Le transform-set décrit la protection ESP des données. L'ACL sélectionne le GRE entre les adresses publiques ; sur R2, source et destination sont inversées.

```cisco
R1(config)# crypto ipsec transform-set TS_AES_SHA esp-aes esp-sha-hmac
R1(config)# ip access-list extended ACL_VPN
R1(config-ext-nacl)# permit gre host 203.0.113.1 host 198.51.100.2
R1(config)# crypto map CMAP_SITE 10 ipsec-isakmp
R1(config-crypto-map)# set peer 198.51.100.2
R1(config-crypto-map)# set transform-set TS_AES_SHA
R1(config-crypto-map)# match address ACL_VPN
R1(config)# interface GigabitEthernet0/0
R1(config-if)# crypto map CMAP_SITE
```

⚠️ Le crypto map s'applique à l'interface physique, jamais à `Tunnel0`. ⚠️ Une ACL qui sélectionne le trafic LAN au lieu du GRE ne déclenchera pas la protection du tunnel dans cette architecture.

## 4. Routage et déclenchement

```cisco
R1(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.2
R1(config)# ip route 192.168.2.0 255.255.255.0 172.16.12.2
R1# ping 172.16.12.2
```

La route par défaut assure la joignabilité du pair ; la route vers le LAN distant passe par le tunnel. Le premier ping vers le tunnel distant crée un paquet GRE intéressant et déclenche ISAKMP.

## 5. Vérification des associations

```cisco
R1# show crypto isakmp sa
198.51.100.2    203.0.113.1     QM_IDLE           1001 ACTIVE
R1# show crypto ipsec sa
  encaps: 12, decaps: 12
```

`QM_IDLE` indique une phase 1 stable, et les compteurs doivent progresser ensemble. ⚠️ Si `MM_NO_STATE` persiste, vérifier la clé, la politique et la joignabilité de la destination du tunnel.

## 6. Diagnostic et MTU

```cisco
R1# debug crypto isakmp
R1# undebug all
```

⚠️ Les `debug` sont à réserver à un diagnostic court car ils consomment le processeur. Le MTU de 1400 tient compte de 20 octets d'IP externe, 24 de GRE et de l'overhead ESP ; le MSS de 1360 retranche les 40 octets d'en-têtes TCP et IP du paquet interne.
