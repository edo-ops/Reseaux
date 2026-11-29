# 20. Évaluation — VPN GRE et IPsec site-à-site

## Consignes

Répondez aux dix questions sans consulter le cours, puis traitez le scénario de dépannage. Les commandes citées doivent être des commandes Cisco IOS valides.

## Questions

**Q1.** Quel problème GRE résout-il et quel problème IPsec résout-il dans un VPN site à site ?

**Q2.** Citez les deux commandes qui définissent les extrémités d'un tunnel GRE et donnent son mode d'encapsulation.

**Q3.** Quelles sont les cinq valeurs typiques d'une `crypto isakmp policy 10` ?

**Q4.** À quoi sert un `crypto ipsec transform-set` ?

**Q5.** Pourquoi l'ACL intéressante doit-elle être miroir sur les deux routeurs ?

**Q6.** Sur quelle interface faut-il appliquer le `crypto map` ?

**Q7.** Quel état doit afficher `show crypto isakmp sa` lorsque la phase 1 est stable ?

**Q8.** Quels compteurs de `show crypto ipsec sa` prouvent un échange bidirectionnel ?

**Q9.** Quelle route statique R1 doit-il posséder pour atteindre le LAN `192.168.2.0/24` ?

**Q10.** Justifiez `ip mtu 1400` et `ip tcp adjust-mss 1360`.

## Corrigé des questions

- **Q1.** GRE crée le tuyau logique et transporte les paquets ; IPsec chiffre, authentifie et protège l'intégrité des données.
- **Q2.** `tunnel source` et `tunnel destination`, complétées de `tunnel mode gre ip`.
- **Q3.** `encr aes`, `hash sha`, `authentication pre-share`, `group 2` et `lifetime 3600`.
- **Q4.** Il définit les algorithmes ESP de chiffrement et d'intégrité, ainsi que le mode tunnel ou transport utilisés en phase 2.
- **Q5.** Source et destination sont inversées selon le sens de circulation : sans miroir, le trafic sortant d'un routeur ne correspond pas à son ACL.
- **Q6.** Sur l'interface physique vers le réseau intermédiaire, ici `GigabitEthernet0/0`.
- **Q7.** `QM_IDLE`.
- **Q8.** `encaps` et `decaps`, qui doivent tous deux progresser.
- **Q9.** `ip route 192.168.2.0 255.255.255.0 172.16.12.2`, c'est-à-dire via le tunnel.
- **Q10.** Les en-têtes supplémentaires réduisent la charge utile à environ 1400 octets ; le MSS retire 40 octets d'en-têtes TCP et IP interne, d'où 1360.

## Scénario de dépannage

Le ping de PC1 vers PC2 échoue. Sur R1, `show crypto isakmp sa` affiche `QM_IDLE` et `show interfaces tunnel 0` indique `up/up`. En revanche, `show crypto ipsec sa` affiche `encaps: 0, decaps: 0`. Sur R2, l'ACL est :

```cisco
ip access-list extended ACL_VPN
 permit gre host 203.0.113.1 host 198.51.100.2
```

1. Diagnostiquez la cause.
2. Donnez la correction complète sur R2.
3. Indiquez la séquence de vérification après correction.

### Corrigé du scénario

1. L'ACL de R2 n'est pas le miroir de celle de R1 : elle répète les source et destination de R1. Le trafic GRE sortant de R2 a pour source `198.51.100.2` et pour destination `203.0.113.1`, il ne correspond donc jamais à l'ACL. Le crypto map de R2 ne chiffre rien, ce qui explique les compteurs nuls malgré une phase 1 stable.

2. Correction sur R2 :

```cisco
R2(config)# ip access-list extended ACL_VPN
R2(config-ext-nacl)# no permit gre host 203.0.113.1 host 198.51.100.2
R2(config-ext-nacl)# permit gre host 198.51.100.2 host 203.0.113.1
R2(config-ext-nacl)# end
R2# clear crypto sa
R2# copy running-config startup-config
```

`clear crypto sa` force une renégociation après la modification. ⚠️ Sur un équipement en production, cette commande interrompt brièvement les tunnels actifs.

3. Vérifications : `show ip access-lists ACL_VPN` doit afficher le miroir correct ; `show crypto ipsec sa` sur R1 et R2 doit montrer des compteurs `encaps` et `decaps` qui progressent ; enfin un ping de PC1 vers PC2 doit réussir.

## Grille de notation sur 20 points

| Élément évalué | Points |
|---|---|
| Dix questions (Q1 \| Q10), 1 point chacune | 10 |
| Scénario : diagnostic de l'ACL non symétrique | 2 |
| Scénario : correction IOS complète sur le bon routeur | 2 |
| Scénario : vérifications pertinentes après correction | 2 |
| Rigueur des commandes, vocabulaire ISAKMP et IPsec | 4 |
| **Total** | **20** |

Une réponse partielle est créditée de 0,5 point lorsque la notion essentielle est correcte. Les réponses qui proposent d'appliquer le crypto map à `Tunnel0` ne sont pas retenues.
