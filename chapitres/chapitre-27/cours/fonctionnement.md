# Méthodologie de dépannage et documentation réseau — Fonctionnement
## 1. Délimiter et horodater
```cisco
R1# show clock
R1# show logging | include %LINK|%LINEPROTO|%OSPF
R1# show version | include uptime|returned to ROM
```

Le journal d'incident est rempli avant toute modification : heure de début, équipements concernés, symptôme et commandes déjà exécutées.

## 2. Observer couche 1 et couche 2
```cisco
SW1# show ip interface brief
SW1# show interfaces gigabitEthernet 0/1
SW1# show interfaces status
SW1# show vlan brief
SW1# show interfaces trunk
SW1# show cdp neighbors
```

Un port en `down/down` signale le câble ou l'absence de `no shutdown`. Des `input errors` ou `CRC` croissants indiquent un problème physique. Sur un trunk, `show interfaces trunk` liste les VLAN autorisés et actifs : un VLAN absent de « Vlans allowed on trunk » ne passera jamais, même si le lien est `up/up`.

```cisco
SW1(config)# interface gigabitEthernet 0/1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk allowed vlan add 10
SW1(config-if)# end
SW1# show interfaces trunk
```
## 3. Vérifier la couche 3

```cisco
R1# show ip interface brief
R1# show ip route
R1# ping 192.168.20.10
R1# traceroute 192.168.20.10
R1# show ip route 192.168.20.0 255.255.255.0
```

`ping` avec cinq points indique une perte totale ; `traceroute` montre le dernier saut joignable. Si la route manque, l'ajout est une seule variable :

```cisco
R1(config)# ip route 192.168.20.0 255.255.255.0 10.0.0.2
R1(config)# end
R1# show ip route static
R1# ping 192.168.20.10
```

⚠️ Vérifier le masque et la passerelle de l'hôte avant d'accuser le routeur : une mauvaise passerelle donne le même symptôme.

## 4. Tester les services et contrôler la sécurité

```cisco
R1# show access-lists
R1# show ip interface gigabitEthernet 0/0 | include access-list
R1# show logging | include %SEC-6-IPACCESSLOGP
```

Les compteurs d'une ACL indiquent si des paquets correspondent réellement à la ligne qui autorise le service. Une règle `deny ip any any` en fin de liste bloque tout trafic non explicitement autorisé.

## 5. Utiliser `debug` avec précaution

```cisco
R1(config)# access-list 100 permit icmp host 192.168.10.10 host 192.168.20.10
R1# debug ip packet 100
R1# undebug all
```

L'ACL 100 sélectionne uniquement le flux à observer. ⚠️ Arrêter immédiatement le debug après lecture ; `show processes cpu` permet de vérifier l'impact.

## 6. Documenter la résolution

| Livrable | Contenu minimal |
|---|---|
| Journal d'incident | heure, symptôme, étapes, cause, correctif, vérification |
| Plan d'adressage | périphérique, interface, IPv4, masque, passerelle |
| Diagramme | équipements, liens, VLAN, trunk |

La cause racine est la modification qui, à elle seule, rétablit le service. Une fois validée, sauvegarder avec `copy running-config startup-config` et consigner la commande exacte dans le journal.
