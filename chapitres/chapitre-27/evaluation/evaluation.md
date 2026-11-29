# Évaluation — Méthodologie de dépannage et documentation

## Questions (10 points)

1. Quelle est la première étape de la méthode en six étapes ?
2. Quelle commande affiche l'état `up/up` ou `down/down` des interfaces en une ligne chacune ?
3. Quelle différence existe-t-il entre `show vlan brief` et `show interfaces trunk` ?
4. Que prouve une route `S 192.168.20.0/24 [1/0] via 10.0.0.2` ?
5. Quelle commande localise le saut où s'arrête un trafic ?
6. Pourquoi un compteur ACL à zéro ne prouve-t-il pas que l'ACL est bonne ?
7. Comment limiter l'impact d'un `debug ip packet` ?
8. Quelle commande arrête tous les debugs actifs ?
9. Citez trois livrables documentaires attendus après un incident.
10. Pourquoi corriger une seule variable à la fois ?

## Corrigé

1. Délimiter le périmètre : qui est touché, depuis quand, quel service.
2. `show ip interface brief`.
3. `show vlan brief` liste les VLAN et leurs ports ; `show interfaces trunk` liste les VLAN autorisés et actifs sur les trunks.
4. Une route statique existe vers ce réseau via le saut `10.0.0.2`.
5. `traceroute <destination>`.
6. Aucun paquet n'a atteint la ligne : le trafic peut ne pas arriver ou être correspondu par une ligne antérieure.
7. Le filtrer avec une ACL de debug, par exemple `debug ip packet 100`, et ne l'activer que brièvement.
8. `undebug all` (ou `no debug all`).
9. Journal d'incident, plan d'adressage, diagramme de topologie à jour.
10. Pour identifier la cause racine : changer plusieurs paramètres empêche de savoir lequel a rétabli le service.

## Grille de notation sur 20

| Critère | Points |
|---|---|
| 10 questions ci-dessus | 10 |
| TP : diagnostic des couches 1/2 puis 3 sans hypothèse prématurée | 3 |
| TP : correctif IOS unique et sauvegarde | 2 |
| TP : rapport d'incident complet | 3 |
| Qualité des vérifications finales `ping` / `show` | 2 |

⚠️ Une réponse qui propose de remplacer `trunk allowed vlan` par une nouvelle liste sans conserver les VLAN existants perd 1 point.

## Scénario de dépannage (bonus)

`ping` de PC2 vers `192.168.10.1` échoue. Sur SW2, `show ip interface brief` indique `g0/1 up/up` et `g0/2 up/up` ; `show vlan brief` contient le VLAN 10. Sur SW1, `show interfaces trunk` affiche « Vlans allowed on trunk : 20 ». R1 répond au `ping` de PC1.

**Questions :** cause probable, commande de correction, deux vérifications après correction.

**Corrigé attendu :** le VLAN 10 n'est pas autorisé sur le trunk de SW1. Correction :

```cisco
SW1# configure terminal
SW1(config)# interface gigabitEthernet 0/1
SW1(config-if)# switchport trunk allowed vlan add 10
SW1(config-if)# end
SW1# show interfaces trunk
SW1# copy running-config startup-config
```

Vérifications : `ping 192.168.10.1` depuis PC2 et `show mac address-table vlan 10` sur SW2. Consigner la cause et le correctif dans le journal d'incident.
