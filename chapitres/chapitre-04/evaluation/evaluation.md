# Évaluation — TCP, UDP et ICMP

## Consignes

Répondez aux dix questions suivantes (1,5 point chacune), puis traitez le scénario de dépannage (5 points). Total : 20 points. Les réponses doivent citer des commandes Cisco IOS lorsque la question le demande.

## Questions

1. Quel est le numéro de protocole IP de TCP, celui d'UDP et celui d'ICMP ?
2. Citez trois ports bien connus et le service associé.
3. Quels sont les trois drapeaux échangés lors du handshake TCP ?
4. Quel champ de l'en-tête TCP permet au récepteur de limiter le débit de l'émetteur ?
5. Pourquoi UDP ne garantit-il pas la livraison des datagrammes ?
6. Quel message ICMP reçoit un expéditeur lorsqu'un routeur détruit un paquet dont le TTL est à zéro ?
7. Quelle commande Cisco IOS affiche la liste des sessions TCP actives d'un routeur ?
8. Quelle commande Cisco IOS affiche les compteurs TCP, UDP et ICMP ?
9. Dans un `ping ip` étendu, à quoi sert l'option « Set DF bit in IP header » ?
10. Que signifient les symboles `!` et `.` dans la sortie d'un ping Cisco IOS ?

## Scénario de dépannage

Depuis PC1, le ping vers 192.168.20.80 réussit, mais le navigateur affiche une erreur sur `http://srv.exemple.local`. Sur R1, `show ip traffic` indique que les compteurs ICMP et UDP augmentent, alors que le compteur TCP reste stable. Décrivez la démarche de dépannage : hypothèses, commandes Cisco IOS et contrôles à effectuer dans Cisco Packet Tracer.

## Corrigé des questions

1. TCP = 6, UDP = 17, ICMP = 1.
2. Par exemple : 22 pour SSH, 53 pour DNS, 80 pour HTTP, 443 pour HTTPS, 20 et 21 pour FTP.
3. `SYN` du client, `SYN-ACK` du serveur, `ACK` du client.
4. Le champ Window Size (fenêtre de réception).
5. UDP n'a ni connexion, ni numéros de séquence, ni accusés de réception, ni retransmissions : il ne conserve aucun état de session.
6. Un message ICMP de type 11 (TTL expiré ou time exceeded).
7. `show tcp brief`.
8. `show ip traffic`.
9. Elle interdit la fragmentation du datagramme IP, ce qui permet de tester la MTU du chemin de bout en bout.
10. `!` indique une réponse ICMP reçue ; `.` indique l'absence de réponse dans le délai imparti.

## Corrigé du scénario

1. Le ping réussit : l'adressage IP et les routes statiques sont corrects. Le problème se situe au niveau applicatif ou DNS.
2. Tester la résolution de nom depuis PC1 (`nslookup srv.exemple.local`) et vérifier l'enregistrement DNS dans les services de SRV1. Si le nom ne se résout pas, corriger l'enregistrement ou l'adresse du serveur DNS configurée sur PC1.
3. Tester l'accès direct `http://192.168.20.80`. S'il fonctionne, le défaut est bien DNS ; s'il échoue, vérifier que le service HTTP est activé sur SRV1 et qu'il écoute sur le port 80.
4. Sur R1, exécuter `show tcp brief` pendant la tentative : aucune session vers le port 80 confirme qu'aucun handshake n'a abouti.
5. Comparer `show ip traffic` avant et après : l'augmentation ICMP et UDP sans augmentation TCP est cohérente avec une requête DNS réussie et une connexion HTTP jamais établie.

## Grille de notation sur 20 points

| Élément évalué | Points |
| --- | --- |
| Questions 1 à 5 | 7,5 |
| Questions 6 à 10 | 7,5 |
| Scénario : hypothèse DNS ou service HTTP pertinent | 2 |
| Scénario : commandes Cisco IOS et PC citées à propos | 2 |
| Scénario : conclusion cohérente avec les compteurs | 1 |

⚠️ Une réponse qui propose de modifier le routage alors que le ping réussit est pénalisée : le diagnostic doit d'abord cibler le DNS et le service HTTP.
