# Corrigés détaillés — STP et RSTP

Retour aux [exercices](questions.md).

## Corrigé 1 — Conséquences d'une boucle

1. La broadcast est relayée sur tous les ports de chaque commutateur, y compris ceux par lesquels elle est déjà passée. Elle tourne donc en boucle et sature les liens : c'est une **tempête de broadcast**.
2. La même adresse MAC source est vue alternativement sur deux ports différents. Le commutateur réécrit sans cesse sa table MAC (« MAC flapping ») et ne sait plus où envoyer les trames destinées à ce poste.
3. STP (802.1D) ou RSTP (802.1w) bloque logiquement un chemin. Sur IOS :

```cisco
SW1(config)# spanning-tree mode rapid-pvst
SW1# show spanning-tree
```

## Corrigé 2 — Élection du root bridge

1. **SW3 est root** : le Bridge ID le plus faible gagne, et sa priorité 4096 est inférieure à 32768.
2. Si SW3 disparaît, SW1 et SW2 ont la même priorité 32768 : l'adresse MAC la plus faible l'emporte, donc **SW1** (`00:11:...`) devient root. Sans configuration explicite, l'élection dépend donc des adresses MAC, ce qui est peu prévisible.
3. Fixation de la priorité :

```cisco
SW1(config)# spanning-tree vlan 1 priority 4096
SW1# show spanning-tree vlan 1
```

⚠️ Les priorités doivent être des multiples de 4096.

## Corrigé 3 — Rôles des ports

Avec des coûts identiques, la comparaison sur le segment SW2-SW3 se fait par le Bridge ID : SW2 (8192) est préféré à SW3 (32768).

| Port | Rôle | État RSTP |
|---|---|---|
| SW2 G0/1 vers SW1 | Root | Forwarding |
| SW3 G0/1 vers SW1 | Root | Forwarding |
| SW2 G0/2 vers SW3 | Designated | Forwarding |
| SW3 G0/2 vers SW2 | Alternate | Discarding |

1. Rôles indiqués dans le tableau.
2. Le port bloqué est `SW3 G0/2`, à l'état **Discarding** en RSTP (Blocking en 802.1D). Il continue d'écouter les BPDU.
3. Après coupure du lien SW1-SW2, SW2 perd son root port : `SW2 G0/2` devient root port et `SW3 G0/2` devient designated, les deux en Forwarding. Le trafic passe alors par `SW2 - SW3 - SW1`.

```cisco
SW3# show spanning-tree interface GigabitEthernet0/2
```

## Corrigé 4 — PortFast et BPDU Guard

1. `portfast` uniquement sur le port vers le **PC utilisateur** (poste final). Le port vers un autre commutateur doit rester un port STP normal, sinon le passage immédiat en forwarding créerait une boucle.
2. BPDU Guard :

```cisco
SW1(config)# interface GigabitEthernet0/0
SW1(config-if)# spanning-tree portfast
SW1(config-if)# spanning-tree bpduguard enable
SW1(config-if)# end
```

La forme globale `spanning-tree portfast default` et `spanning-tree portfast bpduguard default` applique ces réglages à tous les ports d'accès.

3. Après réception d'un BPDU, le port passe en `err-disabled` (visible avec `show interfaces status`). Pour le réactiver :

```cisco
SW1(config)# interface GigabitEthernet0/0
SW1(config-if)# shutdown
SW1(config-if)# no shutdown
SW1(config-if)# end
```

## Corrigé 5 — STP ou RSTP

1. 802.1D utilise `Hello = 2 s`, `Max Age = 20 s`, `Forward Delay = 15 s`, soit 30 à 50 s avant forwarding. 802.1w négocie activement l'état des liens point-to-point et converge en quelques secondes, avec seulement trois états : Discarding, Learning, Forwarding.
2. Commande :

```cisco
SW1(config)# spanning-tree mode rapid-pvst
SW1# show spanning-tree summary
```

3. Les BPDU échangés entre commutateurs doivent décrire le même comportement. Un mélange de modes provoque des incohérences de topologie et des convergences lentes : tous les commutateurs d'un même domaine de couche 2 doivent exécuter le même mode.
