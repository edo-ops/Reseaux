# 02. Évaluation du chapitre

## Questions courtes et QCM (10 points, 1 point par réponse)

1. Quelle est la taille d'une adresse MAC ? a) 32 bits b) 48 bits c) 64 bits d) 128 bits
2. Quel champ d'une trame Ethernet identifie le protocole de couche 3 encapsulé ? a) FCS b) Préambule c) EtherType d) Padding
3. Quelle adresse est utilisée pour une ARP Request ? a) `FF:FF:FF:FF:FF:FF` b) Adresse MAC de la passerelle c) Adresse MAC du switch d) `0.0.0.0`
4. Combien de domaines de collision possède un switch 2960 à 24 ports ? a) 1 b) 2 c) 12 d) 24
5. Quelle commande affiche la table d'apprentissage des adresses MAC sur un switch IOS ? a) `show arp` b) `show mac address-table` c) `show ip route` d) `show version`
6. Quel type d'entrée apparaît dans la table MAC après apprentissage normal ? a) STATIC b) DYNAMIC c) PERMANENT d) LOCAL
7. Quelle commande vide le cache ARP d'un équipement Cisco IOS ? a) `clear arp-cache` b) `clear mac address-table dynamic` c) `reload` d) `no arp`
8. Quelle affirmation est vraie ? a) Le switch sépare les broadcasts par port b) Le hub filtre les trames c) Le switch apprend les MAC à partir de l'adresse source d) Le routeur ne lit jamais l'adresse IP
9. Pour joindre une destination distante, un hôte résout l'adresse MAC : a) Du serveur distant b) De sa passerelle par défaut c) Du switch d) Du DNS
10. Vrai ou faux : une ARP Reply est envoyée en broadcast.

## Corrigé commenté

1. **b** : 48 bits, soit 6 octets, dont 24 bits d'OUI constructeur.
2. **c** : l'EtherType `0x0800` annonce un paquet IPv4, `0x0806` une trame ARP.
3. **a** : la demande est diffusée à tous les hôtes du domaine de broadcast local.
4. **d** : un domaine de collision par port ; en full-duplex, chaque domaine ne contient qu'une paire d'équipements.
5. **b** : `show mac address-table` liste les correspondances MAC, VLAN et port.
6. **b** : les entrées apprises automatiquement sont `DYNAMIC` et expirent après inactivité.
7. **a** : `clear arp-cache` supprime le cache ARP ; `clear mac address-table dynamic` vide la table MAC.
8. **c** : l'apprentissage se fait sur l'adresse MAC source ; le switch ne sépare pas les broadcasts sauf avec des VLAN.
9. **b** : la trame sur le lien local est toujours adressée au prochain saut, c'est-à-dire à la passerelle.
10. **Faux** : la réponse ARP est unicast, adressée directement à l'émetteur de la requête.

## Grille d'évaluation sur 20

| Critère | Points | Attendu |
|---|---|---|
| Questions courtes et QCM | 10 | 10 bonnes réponses |
| Topologie et adressage dans Packet Tracer | 3 | 2 PC, 1 switch, IP et masques corrects |
| Configuration IOS du switch | 3 | Ports d'accès, Vlan1, sauvegarde |
| Observation des tables | 2 | MAC et ARP cohérents après les ping |
| Compte rendu et vocabulaire | 2 | Champs Ethernet, broadcast et domaines corrects |

## Scénario de dépannage (5 points bonus)

**Symptôme** : dans le TP du chapitre, PC1 (`192.168.1.10/24`) ne répond plus au `ping` de PC2 (`192.168.1.20/24`). `show mac address-table` sur SW1 affiche l'adresse MAC de PC1 sur `FastEthernet0/2` alors que PC1 est branché sur `FastEthernet0/1`.

**Cause probable** : PC1 a été débranché puis rebranché sur un autre port, ou un câblage erroné relie PC1 au port `Fa0/2`. La table dynamique contient une entrée obsolète, ce qui envoie les trames vers le mauvais port.

**Commande de diagnostic** :

```cisco
SW1# show mac address-table address 0001.6440.1234
SW1# show interfaces status
```

On compare le port physique indiqué par `show interfaces status` et le port appris dans la table MAC. packet Tracer permet aussi de vérifier visuellement l'extrémité de chaque câble.

**Correction** : déplacer le câble vers le bon port si nécessaire, puis rafraîchir l'apprentissage :

```cisco
SW1# clear mac address-table dynamic
SW1# show mac address-table
```

Après un nouveau `ping` de PC2 vers PC1, l'adresse MAC de PC1 doit apparaître sur `FastEthernet0/1` et les ping doivent réussir à 100 %.
