# Corrigés détaillés — VLAN et trunk 802.1Q

Retour aux [exercices](questions.md).

## Corrigé 1 — Domaines de diffusion

1. **Trois domaines de diffusion** : VLAN 1, VLAN 10 et VLAN 20. Chaque VLAN constitue un domaine distinct, même sur un seul commutateur physique.
2. **Non.** La broadcast est relayée uniquement vers les ports du VLAN d'origine. C'est précisément le rôle de l'isolement de couche 2.
3. Il faut un équipement de couche 3 : routeur avec sous-interfaces (chapitre 08) ou commutateur Layer 3 avec SVI. Sans passerelle, les trames ne peuvent pas changer de VLAN.

```cisco
SW1# show vlan brief
```

La sortie doit montrer trois lignes de VLAN actifs avec les ports associés.

## Corrigé 2 — Champs du tag 802.1Q

1. `0x8100` est l'EtherType réservé à 802.1Q : il signale que l'en-tête Ethernet est suivi d'un tag de 4 octets avant le type réel (`0x0800` pour IPv4, `0x86DD` pour IPv6).
2. Champs du tag :

| Champ | Taille | Rôle |
|---|---|---|
| TPID | 16 bits | Valeur fixe `0x8100` |
| PCP | 3 bits | Classe de priorité 802.1p, de 0 à 7 |
| DEI | 1 bit | Marque une trame éligible à la suppression en cas de congestion |
| VID | 12 bits | Identifiant du VLAN, de 1 à 4094 |

3. Le VID maximum utilisable est **4094**. Avec 12 bits, on dispose de 4096 valeurs ; `0` et `4095` sont réservées, ce qui laisse 4094 VLAN.

## Corrigé 3 — Access ou trunk

1. Imprimante : port d'**accès**, une seule VLAN, trames non taguées.

```cisco
SW1(config)# interface GigabitEthernet0/5
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 20
SW1(config-if)# no shutdown
```

2. Lien entre commutateurs : port **trunk**, car plusieurs VLAN doivent circuler avec leur VID.

```cisco
SW1(config)# interface GigabitEthernet0/6
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk allowed vlan 10,20,30
SW1(config-if)# switchport nonegotiate
SW1(config-if)# no shutdown
```

3. PC envoyant des trames non taguées : port d'**accès**. Un PC standard n'interprète pas les trames taguées.

```cisco
SW1(config)# interface GigabitEthernet0/7
SW1(config-if)# switchport mode access
SW1(config-if)# switchport access vlan 10
SW1(config-if)# no shutdown
```

## Corrigé 4 — Erreur de VLAN natif

1. SW2 reçoit une trame sans tag. Comme son VLAN natif est 99, il classe la trame dans le **VLAN 99**, alors que SW1 l'avait émise pour le VLAN 1. Les trames des VLAN 10 et 20 restent taguées et ne sont pas affectées, mais tout trafic non tagué est mal classé : ARP et broadcasts du VLAN 1 divergent.
2. La commande `show interfaces trunk` affiche la valeur `Native VLAN` et alerte sur le décalage avec l'autre extrémité.

```cisco
SW1# show interfaces trunk
SW2# show interfaces trunk
SW2# show interfaces GigabitEthernet0/1 switchport
```

3. Alignement sur le VLAN 1 des deux côtés (ou création du VLAN 99 et alignement sur 99) :

```cisco
SW2(config)# interface GigabitEthernet0/1
SW2(config-if)# switchport trunk native vlan 1
SW2(config-if)# end
```

⚠️ Après correction, videz les tables MAC pour éliminer les anciens apprentissages erronés :

```cisco
SW2# clear mac address-table dynamic
```

## Corrigé 5 — Diagnostic de ping

Démarche recommandée, dans l'ordre :

1. **État des ports** : `show ip interface brief` et `show interfaces status` sur SW1 et SW2 pour vérifier que `G0/1`, `G0/2` sont `up/up`. Si un port est `down/down`, corriger le câble ou taper `no shutdown`.
2. **Appartenance des ports** : `show vlan brief` sur SW1 et SW2. `G0/2` doit être dans le VLAN 10 des deux côtés ; sinon `switchport access vlan 10`.
3. **Trunk actif** : `show interfaces trunk` sur les deux commutateurs. Le port `G0/1` doit apparaître avec les VLAN 10 et 20 autorisés ; sinon `switchport trunk allowed vlan add 10,20` et `switchport mode trunk`.
4. **Cohérence du VLAN natif** : vérifier `Native VLAN` dans la sortie précédente ; les deux côtés doivent afficher la même valeur. Corriger avec `switchport trunk native vlan 1`.
5. **Apprentissage MAC et configuration IP des PC** : `show mac address-table vlan 10` doit contenir les MAC de PC1 et PC3. Si une seule MAC apparaît, vérifier l'adresse IP et le masque des PC (`Desktop` > `IP Configuration` dans Packet Tracer), puis relancer le ping.

Si toutes les étapes sont valides et que le ping échoue encore, utiliser le mode Simulation de Packet Tracer et l'inspecteur PDU pour voir le VID porté par la trame sur le lien trunk (voir chapitre 06).
