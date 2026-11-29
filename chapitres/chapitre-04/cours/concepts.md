# Concepts — TCP, UDP et ICMP

## 1. Place des protocoles dans la pile IP

IP transporte des datagrammes entre deux hôtes, mais il ne garantit ni la remise ni l'ordre des données. La couche transport (TCP, UDP) ajoute une identification des applications par des **ports**, tandis qu'ICMP fournit des messages de contrôle et d'erreur intégrés au protocole IP.

| Protocole | Numéro IP | Rôle principal | Orientation |
| --- | --- | --- | --- |
| TCP | 6 | Transport fiable, orienté connexion | Flux d'octets |
| UDP | 17 | Transport léger, sans connexion | Datagrammes |
| ICMP | 1 | Diagnostic et signalisation d'erreurs | Messages de contrôle |

⚠️ ICMP n'est pas un protocole de transport d'applications : il voyage directement dans un paquet IP et n'utilise aucun port.

## 2. Les ports

Un port est un champ de 16 bits (0 à 65535) placé dans l'en-tête TCP ou UDP. La paire « adresse IP, port » identifie une communication de bout en bout.

| Plage | Nom | Exemple d'utilisation |
| --- | --- | --- |
| 0 à 1023 | Ports bien connus | 80 pour HTTP, 53 pour DNS |
| 1024 à 49151 | Ports enregistrés | 3306 pour un service de base de données |
| 49152 à 65535 | Ports éphémères | Port source choisi par un client |

| Service | Port | Protocole | Remarque |
| --- | --- | --- | --- |
| FTP-DATA et FTP | 20 et 21 | TCP | Deux connexions distinctes |
| SSH | 22 | TCP | Accès chiffré à un équipement |
| DNS | 53 | UDP et TCP | UDP pour les requêtes courtes |
| DHCP | 67 et 68 | UDP | Serveur version client |
| HTTP | 80 | TCP | Pages web non chiffrées |
| HTTPS | 443 | TCP | Pages web chiffrées |
| SNMP | 161 et 162 | UDP | Requêtes et notifications |

⚠️ Une même adresse IP peut héberger plusieurs services simultanément : ce sont les ports qui les distinguent, pas l'adresse.

## 3. TCP : session et fiabilité

TCP établit une session avant tout échange de données. Le **handshake à trois échanges** synchronise les numéros de séquence des deux extrémités :

1. Le client envoie `SYN` avec son numéro de séquence initial.
2. Le serveur répond `SYN\|ACK` avec son propre numéro de séquence et l'accusé du client.
3. Le client envoie `ACK` ; la session passe à l'état `ESTAB`.

| Mécanisme | Champ ou processus | Effet observé |
| --- | --- | --- |
| Numérotation | Sequence Number | Ordre des segments restauré |
| Accusé de réception | Acknowledgment Number | Confirmation des octets reçus |
| Contrôle de flux | Window Size | Le récepteur limite le débit de l'émetteur |
| Détection de perte | Timeout et retransmission | Le segment perdu est renvoyé |
| Fermeture | `FIN` et `ACK` | Fermeture ordonnée en quatre échanges |

⚠️ Un `show tcp brief` n'affiche que les sessions actives de l'équipement : une session fermée n'y apparaît plus, même si les compteurs globaux ont augmenté.

## 4. UDP : simplicité et rapidité

UDP possède uniquement quatre champs : port source, port destination, longueur et checksum. Il n'y a ni handshake, ni accusé de réception, ni retransmission, ni contrôle de flux. La fiabilité, si elle est nécessaire, doit être apportée par l'application.

⚠️ UDP utilise bien un checksum : son absence de fiabilité ne signifie pas absence de détection d'erreur.

## 5. ICMP : diagnostic et erreurs

| Type ICMP | Code | Signification | Commande associée |
| --- | --- | --- | --- |
| 0 | 0 | Echo Reply | `ping` |
| 3 | 0, 3, 4 | Destination ou port inaccessible | `ping`, `traceroute` |
| 8 | 0 | Echo Request | `ping` |
| 11 | 0 | TTL expiré | `traceroute` |

Le champ **TTL** du datagramme IP est décrémenté d'une unité à chaque routeur. À zéro, le routeur détruit le paquet et renvoie un ICMP type 11 à l'expéditeur : c'est le principe du `traceroute`.

⚠️ Le `ping` étendu permet de fixer la taille, le bit DF et l'interface source ; il est donc plus précis qu'un `ping` simple pour diagnostiquer un problème de MTU.

## Synthèse

TCP fiabilise les applications, UDP minimise les délais, ICMP renseigne sur l'état du réseau. Sur Cisco IOS, `show ip traffic`, `show tcp brief`, `ping` étendu et `traceroute` permettent d'observer ces trois protocoles sans quitter le routeur.
