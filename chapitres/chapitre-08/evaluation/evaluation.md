# Évaluation — Routage inter-VLAN

## Grille de notation (sur 20 points)

| Partie | Contenu | Points |
|---|---|---|
| Questions 1 à 10 | 1 point par bonne réponse | 10 |
| Scénario de dépannage | Analyse et commandes IOS | 6 |
| Restitution du TP 01 | Topologie, configuration, pings vérifiés | 4 |
| **Total** | Synthèse des trois parties | **20** |

## Questions

**Q1.** Pourquoi un routeur est-il nécessaire pour joindre deux VLAN ?

**Q2.** Quelle est l'adresse de passerelle de PC1 (192.168.10.10/24) dans le TP ?

**Q3.** Quelle commande active une interface physique de routeur sans lui attribuer d'adresse IP ?

**Q4.** Quelle commande associe la sous-interface `G0/0.20` au VLAN 20 ?

**Q5.** Que signifie l'état `up/down` d'une sous-interface ?

**Q6.** Quelle commande affiche les routes connectées du routeur ?

**Q7.** Quelle commande affiche l'association entre VID et sous-interface sur R1 ?

**Q8.** Quelle commande globale active le routage sur un commutateur Layer 3 ?

**Q9.** Combien d'adresses IP faut-il configurer sur l'interface physique `G0/0` en router-on-a-stick ?

**Q10.** Quelle commande crée la SVI du VLAN 10 sur un commutateur Layer 3 ?

## Scénario de dépannage (6 points)

Dans le TP 01, PC1 (192.168.10.10/24) ne ping pas PC2 (192.168.20.10/24). Sur R1, `show ip interface brief` affiche `G0/0.10 up/up` et `G0/0.20 administratively down/down`. `show running-config` contient bien `encapsulation dot1q 20` et `ip address 192.168.20.1 255.255.255.0` sur `G0/0.20`.

1. Expliquez l'état `administratively down/down` (2 points).
2. Donnez la commande corrective exacte (2 points).
3. Indiquez deux vérifications à refaire et les résultats attendus (2 points).

---

## Corrigé

### Questions 1 à 10

| Question | Réponse attendue |
|---|---|
| Q1 | Les VLAN sont des domaines de diffusion distincts : le trafic ne peut en sortir que par un équipement de couche 3 |
| Q2 | 192.168.10.1, adresse de `G0/0.10` |
| Q3 | `no ip address` puis `no shutdown` sur l'interface physique |
| Q4 | `encapsulation dot1q 20` en mode configuration de sous-interface |
| Q5 | Couche physique active mais VLAN logique absent ou inactif |
| Q6 | `show ip route` |
| Q7 | `show vlans` |
| Q8 | `ip routing` |
| Q9 | Aucune |
| Q10 | `interface Vlan10`, puis `ip address` et `no shutdown` |

### Corrigé du scénario

1. **Cause** : une sous-interface ne peut pas être `administratively down` si son interface physique est active : l'état signale que la sous-interface elle-même a été désactivée avec la commande `shutdown` (ou que l'interface physique a été désactivée, ce qui aurait aussi affecté `.10`). Ici, `.10` est `up/up`, donc seule `G0/0.20` a été éteinte administrativement.
2. **Correction** :

```cisco
R1# configure terminal
R1(config)# interface GigabitEthernet0/0.20
R1(config-subif)# no shutdown
R1(config-subif)# end
```

3. **Vérifications** :

```cisco
R1# show ip interface brief
R1# show ip route
```

`G0/0.20` doit passer `up/up` et `show ip route` doit afficher `C 192.168.20.0/24 is directly connected, GigabitEthernet0/0.20`. Le ping de PC1 vers PC2 doit alors obtenir quatre réponses ICMP.

### Barème de restitution du TP (4 points)

- 1 point : topologie câblée selon le [schéma](../labs/TP-01/topology.md).
- 1 point : VLAN et trunks configurés sur SW1 et SW2.
- 1 point : sous-interfaces `.10` et `.20` actives avec les bonnes encapsulations et adresses.
- 1 point : pings inter-VLAN réussis et interprétation de `show ip route` et `show vlans`.
