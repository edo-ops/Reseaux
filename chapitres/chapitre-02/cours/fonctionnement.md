# 02. Fonctionnement détaillé — commutation et résolution ARP

## 1. Apprentissage de la table MAC par le switch

À la réception d'une trame, le switch 2960 effectue trois opérations :

1. **Apprentissage** : il associe l'adresse MAC source au port d'entrée et au VLAN, avec un compteur d'âge.
2. **Filtrage/transmission** : si l'adresse MAC destination est connue, la trame n'est envoyée que sur le port correspondant ; sinon, elle est inondée sur les autres ports du VLAN.
3. **Traitement du broadcast** : une adresse `FF:FF:FF:FF:FF:FF` est transmise à tous les ports actifs du VLAN.

La commande `show mac address-table` affiche le VLAN, l'adresse MAC, le type (`DYNAMIC`) et le port appris pour chaque entrée.

⚠️ Une entrée `DYNAMIC` disparaît après inactivité (environ 5 minutes par défaut sur IOS). Une entrée `STATIC`, ajoutée avec `mac address-table static`, reste permanente et peut bloquer un port si une autre interface utilise la même adresse.

## 2. Résolution ARP sur un même réseau local

Dans le TP, PC1 (`192.168.1.10`) veut joindre PC2 (`192.168.1.20`) :

1. PC1 compare IP destination et masque : même sous-réseau, aucune passerelle nécessaire.
2. PC1 consulte son cache ARP. Si l'entrée manque, il émet une **ARP Request** en broadcast.
3. Le switch inonde cette trame sur `FastEthernet0/2` (et tous les autres ports du VLAN 1).
4. PC2 reconnaît son adresse IP et répond en **ARP Reply** unicast à PC1.
5. Les deux caches ARP contiennent désormais la correspondance IP/MAC ; la communication ICMP peut commencer.

```cisco
SW1# show arp
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  192.168.1.2            2    00d0.58ee.9abc  ARPA   Vlan1
Internet  192.168.1.10           1    0001.6440.1234  ARPA   Vlan1
Internet  192.168.1.20           1    0002.1745.5678  ARPA   Vlan1
```

Sur un switch 2960, `show arp` donne le cache de l'interface de gestion `Vlan1`. Pour observer l'échange ARP entre PC1 et PC2, le mode **Simulation** de Packet Tracer affiche la PDU ARP et ses adresses MAC à chaque étape.

Les commandes `clear arp-cache` et `clear mac address-table dynamic` remettent les tables à zéro.

⚠️ Vider les deux tables permet de repartir d'un état propre et d'observer l'apprentissage en direct. Le cache ARP est reconstruit dès le prochain `ping`, la table MAC dès la première trame reçue.

## 3. Configuration de base du switch 2960 du TP

```cisco
Switch> enable
Switch# configure terminal
Switch(config)# hostname SW1
Switch(config)# interface range fastEthernet 0/1 - 2
Switch(config-if-range)# switchport mode access
Switch(config-if-range)# switchport access vlan 1
Switch(config-if-range)# spanning-tree portfast
Switch(config-if-range)# no shutdown
Switch(config-if-range)# exit
Switch(config)# interface vlan 1
Switch(config-if)# ip address 192.168.1.2 255.255.255.0
Switch(config-if)# no shutdown
Switch(config-if)# end
SW1# copy running-config startup-config
```

`interface range` configure plusieurs ports en une seule fois. `spanning-tree portfast` est réservé aux ports connectés à des hôtes : il accélère la transition vers l'état de transfert sans attendre la temporisation STP.

⚠️ Ne jamais activer PortFast sur un port relié à un autre switch ou à un hub : cela peut créer une boucle de couche 2 pendant la convergence de Spanning Tree.

## 4. Domaines de collision et de broadcast dans le TP

| Segment | Domaine de collision | Domaine de broadcast |
|---|---|---|
| PC1 `Fa0` vers SW1 `Fa0/1` | Un (duplex intégral : plus de collision réelle) | VLAN 1 : PC1, PC2, `Vlan1` de SW1 |
| PC2 `Fa0` vers SW1 `Fa0/2` | Un | VLAN 1 : PC1, PC2, `Vlan1` de SW1 |

Le switch crée un domaine de collision par port : avec un lien en full-duplex entre PC et switch, les collisions sont éliminées. Le broadcast reste unique puisqu'aucun routeur ni VLAN supplémentaire n'est présent dans ce TP.

## 5. Sécurité minimale liée à ARP

```cisco
SW1(config)# interface fastEthernet 0/1
SW1(config-if)# switchport port-security
SW1(config-if)# switchport port-security maximum 1
SW1(config-if)# switchport port-security violation shutdown
```

Cette configuration limite le nombre d'adresses MAC autorisées sur `FastEthernet0/1` et protège contre l'usurpation simple d'adresse. En cas de violation, le port passe en `err-disabled` et doit être réactivé avec `shutdown` puis `no shutdown`.
