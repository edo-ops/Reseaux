# 19. Évaluation — filtrage avancé et pare-feu Cisco

## Consignes

Répondez aux dix questions suivantes sans consulter le cours. Chaque réponse doit être courte et précise. Le scénario de dépannage est traité ensuite. Le barème complet figure en fin de document.

## Questions

**Q1.** Quelle différence essentielle existe-t-il entre une ACL standard et une ACL étendue ?

**Q2.** Quel wildcard correspond à un préfixe `/26` et comment écrit-on la correspondance pour le réseau `192.168.5.64/26` ?

**Q3.** Énoncez le principe du *first match* et ses conséquences sur l'ordre des ACE.

**Q4.** Que se passe-t-il pour un paquet qui ne correspond à aucune ACE explicite ?

**Q5.** Qu'information ajoute l'option `log-input` par rapport à `log` ?

**Q6.** Citez les trois plages privées définies par la RFC 1918.

**Q7.** Sur quoi le mode strict de `ip verify unicast reverse-path` se base-t-il pour accepter un paquet ?

**Q8.** Dans un zone-based firewall, quel objet relie deux zones et porte la politique d'inspection ?

**Q9.** Différenciez les actions `inspect` et `pass` d'une `policy-map type inspect`.

**Q10.** Sur quelle interface et dans quel sens faut-il appliquer l'ACL `WAN_IN` du TP ?

## Corrigé des questions

- **Q1.** La ACL standard ne filtre que l'adresse source ; l'ACL étendue filtre aussi la destination, le protocole et les ports.
- **Q2.** `/26` donne le masque `255.255.255.192` et le wildcard `0.0.0.63` ; la chaîne est `192.168.5.64 0.0.0.63`.
- **Q3.** Le routeur s'arrête à la première ACE correspondante ; les règles spécifiques doivent précéder les règles générales.
- **Q4.** Le paquet est rejeté par le `deny ip any any` implicite.
- **Q5.** `log-input` ajoute l'interface d'entrée et l'adresse de couche 2 au message syslog.
- **Q6.** `10.0.0.0/8`, `172.16.0.0/12` et `192.168.0.0/16`.
- **Q7.** Sur la présence d'une route vers la source dans la FIB et sur la correspondance de l'interface de sortie avec l'interface d'entrée.
- **Q8.** Le `zone-pair security`, auquel la politique est attachée par `service-policy type inspect`.
- **Q9.** `inspect` crée un état et autorise les réponses ; `pass` autorise sans créer d'état ni de suivi de session.
- **Q10.** Sur l'interface WAN `GigabitEthernet0/0`, en direction `in`.

## Scénario de dépannage

Un étudiant a configuré l'ACL `WAN_IN` du TP. Le ping depuis `PC-LAN` vers `PC-EXT` échoue, alors que le ping depuis `PC-EXT` vers `PC-LAN` réussit. Sur R1, `show ip access-lists WAN_IN` affiche un compteur qui augmente sur l'ACE `30 deny ip 192.168.0.0 0.0.255.255 any log`. La commande `show ip interface GigabitEthernet0/1` indique `Inbound access list is WAN_IN`.

1. Expliquez la cause du dysfonctionnement.
2. Donnez la séquence de commandes qui corrige le problème.
3. Indiquez deux vérifications à réaliser après correction.

### Corrigé du scénario

1. L'ACL a été appliquée sur `Gi0/1`, le port du LAN, et non sur le port WAN. Les paquets émis par `PC-LAN` arrivent avec une source `192.168.10.10` et sont donc refusés par l'ACE 30 avant d'atteindre `Gi0/0`. Le sens inverse fonctionne car il entre par `Gi0/0`, sans ACL : les requêtes atteignent `PC-LAN` et les réponses sortent de `Gi0/1`, sans filtrage en sortie.

2. Correction :

```cisco
R1(config)# interface GigabitEthernet0/1
R1(config-if)# no ip access-group WAN_IN in
R1(config-if)# exit
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group WAN_IN in
R1(config-if)# end
R1# copy running-config startup-config
```

3. Vérifications : `show ip interface GigabitEthernet0/0` doit afficher `Inbound access list is WAN_IN` et `Gi0/1` ne doit plus afficher d'ACL ; `show ip access-lists WAN_IN` doit montrer les compteurs des ACE 60 et 70 progresser lorsque `PC-LAN` ping `PC-EXT`, tandis que l'ACE 30 reste à zéro.

## Grille de notation sur 20 points

| Élément évalué | Points |
|---|---|
| Dix questions (Q1 \| Q10), 1 point chacune | 10 |
| Scénario : diagnostic exact de l'interface erronée | 2 |
| Scénario : séquence de correction IOS complète | 2 |
| Scénario : pertinence des vérifications proposées | 2 |
| Rigueur syntaxique, usage des wildcards et vocabulaire Cisco | 4 |
| **Total** | **20** |

Une réponse partielle à une question ouvre 0,5 point si la notion essentielle est correcte. Une commande IOS dont le sens ou l'interface est erroné n'est pas comptée dans le scénario.
