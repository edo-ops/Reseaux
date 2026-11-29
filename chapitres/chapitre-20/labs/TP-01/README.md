# TP-01 — Tunnel GRE protégé entre deux sites

## Objectif

Établir entre R1 et R2 un tunnel GRE logique protégé par IPsec en mode site à site, puis vérifier que les postes des deux LAN communiquent à travers le routeur ISP sans que le trafic intéressant circule en clair.

## Matériel Cisco Packet Tracer

- Trois routeurs R1, ISP et R2 (gamme 2911), deux commutateurs S1 et S2 (2960), deux PC-PT et cinq câbles cuivre droit.
- Cisco Packet Tracer 8 ou supérieur. La topologie est décrite dans [topology.md](topology.md), l'adressage dans [addressing.md](addressing.md) et les configurations complètes dans [running-config.txt](configurations/running-config.txt).

⚠️ Les blocs `203.0.113.0/24` et `198.51.100.0/24` sont des préfixes de documentation (RFC 5737) qui simulent les liaisons publiques.


![Topologie du lab — vue d'ensemble](topology.png)

*Schéma Mermaid détaillé : [topology.md](topology.md).*

## Étapes guidées

**1. Montage et adressage des PC.** Câbler R1 vers ISP, ISP vers R2, puis chaque routeur vers son commutateur et son PC. Dans *Desktop*, *IP Configuration*, attribuer `192.168.1.10/24` passerelle `192.168.1.1` à PC1 et `192.168.2.10/24` passerelle `192.168.2.1` à PC2.

**2. Interfaces physiques et joignabilité du pair.**
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 203.0.113.1 255.255.255.252
R1(config-if)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 192.168.1.1 255.255.255.0
R1(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.2
R1# ping 198.51.100.2
```

Résultat attendu : après configuration symétrique de R2 et de l'ISP, le ping de R1 vers l'adresse publique de R2 réussit. Sans cette étape, la phase 1 ISAKMP ne peut pas démarrer.

**3. Interface Tunnel0 sur R1 et R2.**
```cisco
R1(config)# interface Tunnel0
R1(config-if)# ip address 172.16.12.1 255.255.255.252
R1(config-if)# tunnel source 203.0.113.1
R1(config-if)# tunnel destination 198.51.100.2
R1(config-if)# tunnel mode gre ip
R1(config-if)# ip mtu 1400
R1(config-if)# ip tcp adjust-mss 1360
```

Sur R2, utiliser `172.16.12.2`, source `198.51.100.2` et destination `203.0.113.1`. Vérifier avec `show interfaces tunnel 0` : l'interface et le protocole doivent être `up`.

**4. Phase 1 ISAKMP sur les deux routeurs.**
```cisco
R1(config)# crypto isakmp policy 10
R1(config-isakmp)# encr aes
R1(config-isakmp)# hash sha
R1(config-isakmp)# authentication pre-share
R1(config-isakmp)# group 2
R1(config)# crypto isakmp key CISCO-VPN-2026 address 198.51.100.2
```

La clé et les paramètres doivent être identiques sur R2, avec l'adresse de pair inversée. ⚠️ Une faute de frappe dans la clé empêche `QM_IDLE` d'apparaître.

**5. Phase 2, ACL miroir et crypto map sur R1.**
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

Sur R2, l'ACE doit être `permit gre host 198.51.100.2 host 203.0.113.1` et le `set peer` doit viser `203.0.113.1`. ⚠️ Le crypto map s'applique à `Gi0/0`, jamais à `Tunnel0`.

**6. Routage des LAN par le tunnel.**
```cisco
R1(config)# ip route 192.168.2.0 255.255.255.0 172.16.12.2
R2(config)# ip route 192.168.1.0 255.255.255.0 172.16.12.1
```

⚠️ N'utilisez pas l'adresse publique du pair comme next-hop pour le LAN distant : le trafic contournerait le tunnel.

**7. Déclenchement et vérification IPsec.** Pinguer PC1 vers PC2 depuis le PC, puis observer R1.
```cisco
R1# show crypto isakmp sa
R1# show crypto ipsec sa
```

Résultat attendu : `show crypto isakmp sa` affiche `QM_IDLE` ; `show crypto ipsec sa` montre `encaps` et `decaps` non nuls et le transform-set `TS_AES_SHA` ; le ping PC1 vers PC2 réussit avec des pertes nulles. Si les compteurs restent à zéro, vérifier l'ACL miroir puis relancer un ping depuis PC1.

**8. Contrôle du MTU et sauvegarde.**
```cisco
R1# ping 172.16.12.2 size 1400 df-bit
R1# copy running-config startup-config
```

Résultat attendu : le ping avec `df-bit` à 1400 octets réussit, ce qui confirme que `ip mtu 1400` et `ip tcp adjust-mss 1360` évitent la fragmentation. Un ping à 1500 octets avec `df-bit` doit échouer.

## Critères de réussite

- PC1 et PC2 échangent des pings via `172.16.12.0/30`.
- La phase 1 est en `QM_IDLE` et les compteurs ESP progressent dans les deux sens.
- L'ACL intéressante est symétrique et le crypto map est appliqué aux deux interfaces WAN.
