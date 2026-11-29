# Corrections détaillées — TCP, UDP et ICMP

## Exercice 1 — Ports et protocoles

- HTTP : port TCP 80. Le service écoute sur ce port et accepte une connexion par client.
- DNS : port UDP 53 pour les requêtes courtes. Le serveur Packet Tracer répond sur le même port source de la requête.
- HTTP nécessite une session car il transporte un flux de données structuré où l'ordre et l'intégrité comptent : TCP fournit numéros de séquence, accusés de réception et retransmissions. DNS échange une requête et une réponse courtes : UDP suffit et évite l'overhead d'un handshake.

⚠️ Le fait qu'un service utilise TCP n'implique pas que la couche IP garantisse le chemin : la table de routage reste indispensable sur R1 et R2.

## Exercice 2 — Handshake TCP

1. Le client envoie un segment avec le drapeau `SYN` à 1 et son numéro de séquence initial.
2. Le serveur répond avec `SYN` et `ACK` à 1 : il annonce son propre numéro de séquence et confirme avoir reçu le `SYN` du client.
3. Le client envoie un segment avec `ACK` à 1 confirmant le numéro de séquence du serveur. L'état passe à `ESTAB`.

Si le dernier `ACK` n'atteint jamais le serveur, celui-ci reste en attente et retransmet son `SYN-ACK` jusqu'à un timeout. Le client considère pourtant la session comme établie : les premiers segments de données pourront être retransmis par TCP.

## Exercice 3 — Fiabilité

| Mécanisme | Champ ou processus | Effet |
| --- | --- | --- |
| Numérotation des octets | Sequence Number | Remise dans l'ordre et détection des trous |
| Accusé de réception | Acknowledgment Number | Confirmation des octets reçus |
| Contrôle de flux | Window Size | Adaptation au débit du récepteur |
| Détection et retransmission | Timeout et RTO | Remplacement d'un segment perdu |

UDP ne met pas en œuvre ces mécanismes : son en-tête ne contient que quatre champs (port source, port destination, longueur, checksum). Il ne maintient aucun état de session et laisse la fiabilité, si elle est requise, à l'application.

## Exercice 4 — Ping étendu et TTL

Le succès à 1400 octets avec bit DF montre que le chemin supporte au moins cette taille sans fragmentation. L'échec à 1800 octets signale une MTU plus faible sur le chemin : avec DF, le routeur ne fragmente pas et renvoie un ICMP de type 3 indiquant la fragmentation nécessaire. Il faut réduire la taille du ping (ou ajuster la MTU de l'interface Cisco IOS concernée).

La commande de consultation est :

```cisco
R2# show ip interface gigabitEthernet 0/0
```

Le `traceroute` affiche d'abord 10.0.0.2 car R2 est le premier routeur traversé : le paquet émis avec TTL 1 est décrémenté à 0 par R2, qui répond par un ICMP de type 11. Le second paquet porte TTL 2, atteint le serveur et obtient un Echo Reply.

## Exercice 5 — Analyse de compteurs

- TCP : 26 moins 12 = 14 segments, correspondant au handshake, aux données HTTP et à la fermeture.
- UDP : 12 moins 8 = 4 datagrammes, correspondant à la requête DNS et à sa réponse (et à leurs éventuelles variations dans le TP).
- ICMP : 15 moins 4 = 11 messages, correspondant aux cinq Echo Request et cinq Echo Reply du ping plus un message de contrôle.

La session TCP encore ouverte se consulte avec :

```cisco
R1# show tcp brief
```

⚠️ `show ip traffic` compte les paquets traités par le routeur, pas les événements applicatifs : les chiffres dépendent du nombre exact de segments échangés et peuvent varier d'une exécution à l'autre du TP.
