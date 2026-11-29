# Évaluation — STP et RSTP

## Grille de notation (sur 20 points)

| Partie | Contenu | Points |
|---|---|---|
| Questions 1 à 10 | 1 point par bonne réponse | 10 |
| Scénario de dépannage | Diagnostic et commandes IOS | 6 |
| Restitution du TP 01 | Triangle, rôles et bascule vérifiés | 4 |
| **Total** | Synthèse des trois parties | **20** |

## Questions

**Q1.** Quel problème une boucle de couche 2 provoque-t-elle ?

**Q2.** Quel critère détermine le root bridge ?

**Q3.** Quelle est la priorité par défaut d'un commutateur Cisco dans le VLAN 1 ?

**Q4.** Quel est le rôle du port qui mène vers la racine sur un commutateur non-root ?

**Q5.** Dans quel état RSTP se trouve un port redondant non utilisé ?

**Q6.** Quelle commande affiche le Bridge ID et les rôles de ports ?

**Q7.** Quelle commande active le mode RSTP par VLAN ?

**Q8.** Sur quel type de port faut-il activer `spanning-tree portfast` ?

**Q9.** Que fait `spanning-tree bpduguard enable` ?

**Q10.** Combien de temps faut-il approximativement à 802.1D pour converger, contre RSTP ?

## Scénario de dépannage (6 points)

Dans le triangle du TP 01, SW1 est la racine attendue. Pourtant `show spanning-tree vlan 1` sur SW3 indique que `SW2` est root, et le port `G0/2` de SW3 est `FWD` en même temps que `G0/2` de SW2.

1. Donnez deux causes possibles (2 points).
2. Indiquez les commandes IOS pour vérifier les priorités et le mode (2 points).
3. Donnez la correction pour que SW1 redevienne la racine (2 points).

---

## Corrigé

### Questions 1 à 10

| Question | Réponse attendue |
|---|---|
| Q1 | Tempête de broadcast, instabilité de la table MAC, trames dupliquées |
| Q2 | Le Bridge ID le plus faible (priorité, puis MAC en cas d'égalité) |
| Q3 | 32768 |
| Q4 | Root port |
| Q5 | Discarding |
| Q6 | `show spanning-tree` ou `show spanning-tree vlan 1` |
| Q7 | `spanning-tree mode rapid-pvst` |
| Q8 | Port d'accès connecté à un poste final, jamais un trunk |
| Q9 | Désactive le port s'il reçoit un BPDU inattendu (état err-disabled) |
| Q10 | 30 à 50 s pour 802.1D, quelques secondes pour RSTP |

### Corrigé du scénario

1. Causes possibles :
   - La priorité de SW1 n'a pas été configurée ou n'a pas été sauvegardée : SW1 est resté à 32768 et SW2 (priorité plus basse ou même priorité avec une MAC plus faible) a été élu.
   - Le mode STP est incohérent ou le port de SW3 n'est pas traité comme redondant (par exemple PortFast appliqué sur un lien entre commutateurs), ce qui laisse deux ports en forwarding sur le même segment.

2. Vérifications :

```cisco
SW1# show spanning-tree vlan 1
SW2# show spanning-tree vlan 1
SW3# show spanning-tree vlan 1
SW1# show spanning-tree summary
SW3# show spanning-tree interface GigabitEthernet0/2
```

3. Correction :

```cisco
SW1(config)# spanning-tree mode rapid-pvst
SW1(config)# spanning-tree vlan 1 priority 4096
SW1(config)# end
```

Appliquez le même mode sur SW2 et SW3, puis retirez tout `spanning-tree portfast` des ports trunk. Après recalcul, SW1 doit afficher `This bridge is the root` et `SW3 G0/2` doit revenir en `Alternate / Discarding`.

### Barème de restitution du TP (4 points)

- 1 point : triangle câblé avec les trois liens actifs.
- 1 point : mode `rapid-pvst` et priorités 4096/8192 appliquées.
- 1 point : rôles identifiés correctement avant coupure (racine, root, designated, alternate).
- 1 point : bascule observée après `shutdown` du lien SW1-SW2, pings rétablis et configuration remise en état.
