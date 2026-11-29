# 01. Évaluation du chapitre

## Questions courtes et QCM (10 points, 1 point par réponse)

1. Combien de couches comporte le modèle OSI ? a) 4 b) 5 c) 7 d) 9
2. Quelle est la PDU de la couche 2 du modèle OSI ? a) Bit b) Trame c) Paquet d) Segment
3. Quel équipement sépare deux domaines de broadcast par défaut ? a) Hub b) Switch c) Routeur d) PC
4. Quelle commande affiche la version d'IOS et l'uptime d'un routeur ? a) `show version` b) `show arp` c) `show mac address-table` d) `show clock`
5. Quel mode CLI est représenté par l'invite `R1(config)#` ? a) User EXEC b) Privileged EXEC c) Configuration globale d) Configuration d'interface
6. Quelle commande active une interface précédemment désactivée ? a) `no shutdown` b) `shutdown` c) `enable` d) `reload`
7. Dans une trame envoyée par PC1 à sa passerelle, quelle adresse MAC destination est utilisée ? a) Celle de PC2 b) Celle du port `GigabitEthernet0/0` de R1 c) Celle de SW1 d) Une adresse de broadcast
8. Quelle commande enregistre la configuration active en mémoire non volatile ? a) `copy startup-config running-config` b) `copy running-config startup-config` c) `show running-config` d) `write terminal`
9. Vrai ou faux : l'adresse IP de destination change à chaque routeur traversé.
10. Quel protocole permet à PC1 de connaître l'adresse MAC de sa passerelle ? a) DNS b) DHCP c) ARP d) ICMP

## Corrigé commenté

1. **c** : le modèle OSI comporte 7 couches, de Physique à Application.
2. **b** : la couche 2 manipule la trame ; la couche 1 manipule les bits.
3. **c** : chaque interface de routeur constitue un domaine de broadcast distinct ; le switch ne sépare que les domaines de collision.
4. **a** : `show version` affiche la version logicielle, le modèle, la mémoire et l'uptime.
5. **c** : l'invite `(config)#` indique le mode de configuration globale ; `(config-if)#` indique le mode interface.
6. **a** : `no shutdown` annule la commande `shutdown` et rend l'interface opérationnelle.
7. **b** : la trame est destinée à la passerelle par défaut, dont l'adresse MAC est appris via ARP.
8. **b** : `copy running-config startup-config` sauvegarde la configuration active dans la NVRAM.
9. **Faux** : l'adresse IP de destination reste inchangée ; seule l'adresse MAC est réécrite à chaque saut.
10. **c** : ARP résout une adresse IPv4 en adresse MAC sur le lien local.

## Grille d'évaluation sur 20

| Critère | Points | Attendu |
|---|---|---|
| Questions courtes et QCM | 10 | 10 bonnes réponses |
| Topologie montée dans Packet Tracer | 3 | 4 équipements, 3 liaisons au vert |
| Configuration IP et sauvegarde | 3 | Adresses correctes, `copy running-config startup-config` |
| Vérifications `show` et `ping` | 2 | Sorties interprétées, 100 % de réussite |
| Clarté du compte rendu | 2 | Vocabulaire OSI et IOS exact |

## Scénario de dépannage (5 points bonus)

**Symptôme** : PC1 (`192.168.10.10/24`) ne peut pas joindre PC2 (`192.168.20.10/24`) ; le `ping` affiche `Request timed out`. Depuis R1, le `ping` vers PC2 réussit. `show ip interface brief` sur R1 indique `GigabitEthernet0/0 up/up` et `GigabitEthernet0/1 up/up`.

**Cause probable** : la passerelle par défaut est absente ou erronée sur PC1. PC1 essaie alors d'envoyer la trame directement à une adresse MAC de PC2, qui se trouve sur un autre domaine de broadcast : l'ARP échoue.

**Commande de diagnostic** :

```cisco
R1# show running-config interface gigabitEthernet 0/0
R1# show ip interface brief
```

Sur PC1, ouvrir **Desktop → Command Prompt** et lancer `ipconfig` : la ligne `Default Gateway` est vide ou différente de `192.168.10.1`.

**Correction** : dans **Desktop → IP Configuration** de PC1, saisir `192.168.10.1` comme passerelle par défaut, puis relancer `ping 192.168.20.10` : la réussite est de 5/5. Si l'erreur persiste, vérifier le masque `255.255.255.0` sur PC1.
