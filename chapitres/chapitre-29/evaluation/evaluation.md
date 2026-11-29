# 29. Évaluation du projet multisite — grille sur 100 points

## 1. Grille de notation

| Critère | Points | Preuve attendue |
|---|---|---|
| Conception et plan d'adressage | 10 | LAN, WAN, loopbacks, tunnels et HSRP sans conflit |
| Topologie et câblage Packet Tracer | 10 | `.pkt` complet, 4 routeurs, 2 switchs, serveur de supervision |
| OSPF et annonces maîtrisées | 15 | `show ip ospf neighbor` `FULL`, aucun LAN annoncé |
| HSRP et bascule | 15 | `show standby brief` avant, pendant et après panne |
| GRE et chiffrement IPsec | 20 | `show crypto isakmp sa`, `show crypto ipsec sa`, compteurs actifs |
| NAT avec exemption | 10 | Aucune traduction inter-sites, PAT vers `203.0.113.1` |
| Supervision SNMP/syslog/NTP | 10 | `show logging`, `show ntp status`, lecture SNMP |
| Documentation et sauvegarde | 5 | Schéma, adressage, configs commentées, `startup-config` |
| Soutenance | 5 | Explications sur le choix des routes statiques et du tracking |

⚠️ Un projet où les LAN sont annoncés dans OSPF perd 10 points sur le critère OSPF **et** 10 points sur le chiffrement : le tunnel n'est alors plus emprunté.

Seuil de validation : **70/100**, avec au moins 12/20 au chiffrement et 10/15 à la bascule.

## 2. Questions de soutenance avec corrigé

1. **Pourquoi l'IP HSRP est-elle celle des PC et non l'IP de R-A1 ?** Parce que l'IP virtuelle reste la même quelle que soit la panne : les postes n'ont pas à modifier leur passerelle, seul le routeur qui répond à l'ARP change.
2. **Que mesure le `track GigabitEthernet0/1 30` ?** Il retire 30 points de priorité à R-A1 quand l'interface WAN passe down. La priorité passe de 110 à 80, donc sous celle de R-A2 (100), ce qui déclenche la bascule.
3. **Pourquoi `preempt` est-il configuré des deux côtés ?** Pour que le routeur principal reprenne automatiquement son rôle après rétablissement du lien ; sans lui, il resterait standby jusqu'à une nouvelle panne de l'actif.
4. **Pourquoi annoncer les loopbacks et pas les LAN dans OSPF ?** Les loopbacks sont les sources/destinations GRE et doivent être joignables via le WAN ; si les LAN étaient annoncés, le trafic inter-sites choisirait le chemin clair OSPF au lieu du tunnel chiffré.
5. **À quoi sert `tunnel source Loopback0` ?** À rendre l'interface Tunnel indépendante d'une interface physique : tant que la loopback est joignable par OSPF, le tunnel reste up même si le chemin WAN change.
6. **Quelle est la liste d'intérêt IPsec et que contient-elle ?** `access-list 110 permit gre host 10.0.0.1 host 10.0.0.3` : elle sélectionne uniquement le trafic GRE encapsulé entre les loopbacks, pas les ping des postes.
7. **Quel rôle joue la crypto map sur `Gi0/1` ?** Elle associe le peer, le transform-set et la liste d'intérêt à l'interface de sortie physique, ce qui déclenche la négociation IKE et l'encapsulation ESP des paquets GRE sortants.
8. **Pourquoi la séquence 10 de la route-map NAT est-elle en `deny` ?** En route-map NAT, `deny` signifie « exclure ce trafic de la traduction ». Le trafic inter-sites doit conserver ses adresses privées pour traverser le tunnel.
9. **Comment vérifier que le trafic inter-sites n'est pas traduit ?** Lancer un ping de PC-A vers PC-B puis `show ip nat translations` : aucune entrée locale `192.168.10.x` vers globale `172.16.x.x` ne doit apparaître pour cette destination ; les compteurs `encaps`/`decaps` du tunnel progressent.
10. **Pourquoi synchroniser les horloges avec NTP avant un incident ?** Pour corréler dans le temps les messages syslog des quatre routeurs, la perte du voisin OSPF, la bascule HSRP et l'établissement de la SA IPsec.

## 3. Scénario de dépannage

**Symptôme.** `show standby brief` indique R-A2 active, R-A1 standby, alors que `Gi0/1` de R-A1 est `up/up` et que `show ip ospf neighbor` est `FULL`. Les PC du site A passent par R-A2.

**Corrigé attendu.** (a) La cause probable est un `standby 10 track` resté en état « down » dans la table HSRP (interface tracking non rafraîchie après `no shutdown`), ou une priorité de R-A1 modifiée puis non restaurée. Un second cas possible : `preempt` absent sur R-A1 alors qu'il a été redémarré après R-A2. (b) Contrôles : `show standby` affiche le `track object` et les priorités courantes ; `show running-config interface GigabitEthernet0/0` confirme les valeurs configurées ; `show standby brief` après `clear ip arp` sur les PC confirme le propriétaire du VIP. (c) Correction : `no standby 10 track GigabitEthernet0/1 30` puis reconfigurer le tracking, ou `standby 10 preempt` si absent ; vérifier ensuite que R-A1 redevient active et que `show crypto ipsec sa` sur le tunnel primaire recommence à compter. Ne pas modifier la priorité de R-A2 : c'est le routeur de secours, sa valeur doit rester 100.
