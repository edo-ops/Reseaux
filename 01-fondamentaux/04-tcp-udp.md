[← 3. Ethernet, ARP et VLAN](03-ethernet-vlan.md) · [Sommaire](../README.md) · [5. ICMP, ping, traceroute et MTU →](05-icmp-mtu.md)

---

# 4. TCP et UDP

## 4.1 Deux transports, deux philosophies

TCP et UDP occupent la couche 4. Le transport reçoit les données de
l'application et les confie à IP.

| Critère | TCP (RFC 793) | UDP (RFC 768) |
|---|---|---|
| Connexion | Oui, avant tout échange | Non, sans état |
| Fiabilité | Accusés, retransmissions, ordre | Aucune garantie |
| Contrôle de flux | Fenêtre glissante | Aucun |
| Congestion | cwnd, slow start, avoidance | Aucun |
| Unité | Segment (flux d'octets) | Datagramme (messages) |
| En-tête | 20 à 60 octets | 8 octets |
| Exemples | HTTP, SSH, Telnet, SMTP | DNS, DHCP, SNMP, TFTP |

Un flux TCP est un **flux d'octets** : il n'y a pas de frontière de message.
UDP conserve les frontières mais peut perdre, dupliquer ou réordonner.

## 4.2 TCP : handshake et numéros de séquence

La connexion démarre par SYN / SYN-ACK / ACK. Chaque octet porte un numéro de
séquence ; l'ACK indique le prochain octet attendu.

```text
 PC-A                                  R1 (serveur Telnet)
 SYN SEQ=x  ─────────────────────────►  LISTEN
            ◄────────────────────────  SYN-ACK SEQ=y, ACK=x+1
 ACK=x+1,y+1 ───────────────────────►  ESTABLISHED
 [ données HTTP/1.1 GET / , PSH, ACK ]
```

Une perte est détectée par expiration du RTO (*retransmission timeout*) ou par
trois ACK dupliqués (*fast retransmit*). Le checksum IP/TCP détecte une
corruption, mais n'authentifie pas l'expéditeur.

## 4.3 Fenêtre, congestion et états

Le débit est borné par `min(rwnd, cwnd)` : **rwnd** est annoncée par le
récepteur (contrôle de flux), **cwnd** est calculée par l'émetteur (contrôle de
congestion). Les algorithmes classiques sont Reno, CUBIC et BBR.

| État | Signification |
|---|---|
| `LISTEN` | serveur en attente d'un SYN |
| `SYN-SENT`, `SYN-RECV` | handshake en cours |
| `ESTABLISHED` | connexion utilisable |
| `FIN-WAIT`, `CLOSE-WAIT`, `LAST-ACK` | fermeture en cours |
| `TIME-WAIT` | attente de 2 × MSL avant libération du quadruplet |

> ⚠️ `TIME-WAIT` est un état normal, pas une fuite : il garantit l'arrivée du
> dernier ACK et l'expiration des segments attardés.

## 4.4 UDP et ports connus

| Port | Protocole | Transport | Remarque |
|---|---|---|---|
| 23 | Telnet | TCP | accès VTY d'un routeur (à éviter, préférer SSH 22) |
| 53 | DNS | UDP + TCP | UDP pour les requêtes courtes |
| 67 / 68 | DHCP | UDP | serveur / client |
| 69 | TFTP | UDP | sauvegarde de configuration IOS |
| 161 | SNMP | UDP | supervision |
| 80 | HTTP | TCP | serveur Web de Packet Tracer |

Un même numéro peut être utilisé en TCP et en UDP par des sockets distinctes.

## 4.5 Observer les transports avec IOS

```text
R1# show tcp brief
R1# show ip traffic
R1# show control-plane host open-ports
R1# clear tcp tcb
```

`show tcp brief` liste les sessions TCP avec les adresses et les ports locaux
et distants. `show ip traffic` fournit des compteurs globaux (IP, ICMP, TCP,
UDP, fragments, erreurs) : très utile pour voir si des segments sont
retransmis ou si des ports sont injoignables. Sur un Catalyst, le pendant
applicatif est `show ip traffic` et `show arp` pour la couche inférieure.

> ⚠️ Les compteurs de `show ip traffic` sont cumulatifs depuis le dernier
> démarrage. Relevez-les avant et après le test, ou utilisez
> `clear ip traffic` (⚠️ efface les statistiques) pour isoler une mesure.

## 4.6 Lab Packet Tracer

Topologie : **PC-A**, **SW-2960**, **R1 (1941)** et **Server**.

```text
 PC-A 192.168.10.10 ── Fa0/1 ── SW ── Fa0/24 ── GE0/0 R1 192.168.10.1
 Server 192.168.10.80 ── Fa0/2 ──┘         (services HTTP et TFTP activés)
```

1. Configurez les adresses du PC, du serveur et de R1 (`ip address` +
   `no shutdown`). Les PC utilisent `192.168.10.1` comme passerelle.
2. Sur le serveur : *Services → HTTP* → vérifiez que le service est *On*.
   Activez aussi le service **TFTP** pour l'étape 5.
3. Depuis PC-A : *Desktop → Web Browser* → `http://192.168.10.80`. La page par
   défaut de Packet Tracer doit s'afficher : une session TCP sur le port 80
   a été ouverte.
4. Depuis PC-A : *Desktop → Command Prompt* → `telnet 192.168.10.1`. Sur R1,
   configurez au préalable `line vty 0 4`, `password cisco`, `login`.

```text
R1# show tcp brief
R1# show ip traffic
R1# show running-config | section line vty
R1# write memory
```

Résultat attendu (extrait) :

```text
TCB       Local Address           Foreign Address        (state)
...       192.168.10.1.23         192.168.10.10.1030     ESTAB
...       192.168.10.1.80         ...                    ESTAB
```

5. Sauvegardez la configuration via TFTP : `copy running-config tftp:`,
   adresse `192.168.10.80`, nom `R1-config`. Le serveur doit confirmer
   l'écriture du fichier.

> ⚠️ Telnet transmet les mots de passe en clair. En production, utilisez SSH
> (`ip domain-name`, `crypto key generate rsa`, `transport input ssh`). Ici,
> Telnet sert uniquement à rendre la session TCP visible dans Packet Tracer.

## 4.7 Pièges courants

1. Un port ouvert ne prouve pas que l'application répond : `show tcp brief`
   montre l'état `ESTAB`, pas le contenu échangé.
2. Une session bloquée en `SYN-SENT` indique un filtrage ou une absence de
   route retour : contrôlez `show ip route` et `show ip interface brief`.
3. Les tests UDP ne donnent pas d'accusé : validez avec le service applicatif
   (DNS, TFTP) dans Packet Tracer.
4. Pensez à `write memory` après chaque lab : la configuration `running-config`
   disparaît au rechargement.

---

[← 3. Ethernet, ARP et VLAN](03-ethernet-vlan.md) · [Sommaire](../README.md) · [5. ICMP, ping, traceroute et MTU →](05-icmp-mtu.md)
