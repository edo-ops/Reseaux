# Évaluation — VLAN et trunk 802.1Q

## Grille de notation (sur 20 points)

| Partie | Contenu | Points |
|---|---|---|
| Questions 1 à 10 | 1 point par bonne réponse | 10 |
| Scénario de dépannage | Diagnostic structuré et commandes pertinentes | 6 |
| Restitution du TP 01 | Topologie câblée, configs appliquées, pings vérifiés | 4 |
| **Total** | Synthèse des trois parties | **20** |

Aucune documentation n'est autorisée pour les questions 1 à 10.

## Questions

**Q1.** Qu'appelle-t-on domaine de diffusion ?

**Q2.** Combien de domaines de diffusion existe-t-il sur un commutateur où les VLAN 1, 10 et 20 sont actifs ?

**Q3.** Quel est l'EtherType d'une trame taguée 802.1Q ?

**Q4.** Quelle est la taille du champ VID dans le tag 802.1Q ?

**Q5.** Quel est le VID maximal utilisable pour un VLAN ?

**Q6.** Quelle commande affiche la liste des VLAN et leurs ports d'appartenance ?

**Q7.** Quelle commande affiche le VLAN natif et les VLAN autorisés sur les trunks ?

**Q8.** Quelle commande place le port `G0/2` dans le VLAN 10 en mode access ?

**Q9.** Pourquoi une broadcast du VLAN 10 n'atteint-elle pas les ports du VLAN 20 ?

**Q10.** Dans le TP 01, pourquoi le ping de PC1 vers PC2 échoue-t-il ?

## Scénario de dépannage (6 points)

Dans la topologie du TP 01, le ping de PC1 (192.168.10.10) vers PC3 (192.168.10.11) échoue. `show vlan brief` sur SW1 indique `G0/2` dans le VLAN 10 ; sur SW2, `G0/2` est dans le VLAN 1. `show interfaces trunk` affiche `G0/1` trunk sur les deux commutateurs avec les VLAN 10 et 20 autorisés et natif 1.

1. Identifiez la cause probable (2 points).
2. Donnez les commandes IOS exactes pour corriger SW2 (2 points).
3. Indiquez deux vérifications à refaire après correction, avec le résultat attendu (2 points).

---

## Corrigé

### Questions 1 à 10

| Question | Réponse attendue |
|---|---|
| Q1 | Ensemble des ports vers lesquels une trame de diffusion est relayée |
| Q2 | Trois domaines, un par VLAN |
| Q3 | `0x8100` |
| Q4 | 12 bits |
| Q5 | 4094 |
| Q6 | `show vlan brief` |
| Q7 | `show interfaces trunk` |
| Q8 | `switchport mode access` puis `switchport access vlan 10` sur `G0/2` |
| Q9 | Le VLAN définit un domaine de diffusion distinct : la broadcast est limitée aux ports du VLAN d'origine |
| Q10 | PC1 est dans le VLAN 10 et PC2 dans le VLAN 20 ; sans routeur ou SVI, aucun routage inter-VLAN n'est possible |

### Corrigé du scénario

1. **Cause** : le port `G0/2` de SW2, relié à PC3, n'appartient pas au VLAN 10. PC3 émet et reçoit dans le VLAN 1 alors que PC1 est dans le VLAN 10. Le trunk fonctionne, mais le tag VID 10 arrive sur un port qui n'appartient pas à ce VLAN ; la trame n'est donc jamais transmise à PC3.
2. **Correction** :

```cisco
SW2# configure terminal
SW2(config)# interface GigabitEthernet0/2
SW2(config-if)# switchport mode access
SW2(config-if)# switchport access vlan 10
SW2(config-if)# no shutdown
SW2(config-if)# end
```

3. **Vérifications** :

```cisco
SW2# show vlan brief
SW2# show mac address-table vlan 10
```

`show vlan brief` doit afficher `G0/2` sous VLAN 10. `show mac address-table vlan 10` doit contenir les adresses MAC de PC1 et PC3, apprises via le trunk. Le ping depuis PC1 doit alors obtenir quatre réponses.

### Barème de restitution du TP (4 points)

- 1 point : topologie câblée conformément au [schéma](../labs/TP-01/topology.md).
- 1 point : VLAN 10 et 20 créés sur SW1 et SW2 avec les noms attendus.
- 1 point : trunk et ports d'accès configurés, vérifiés par `show interfaces trunk`.
- 1 point : résultats de ping intra-VLAN réussis et inter-VLAN infructueux correctement expliqués.
