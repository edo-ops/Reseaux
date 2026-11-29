[← 16. TLS, PKI et certificats](16-tls-pki.md) · [Sommaire](../README.md) · [18. IPv6 : adressage, SLAAC, DHCPv6 →](../04-avance/18-ipv6.md)

---

# 17. Supervision et détection réseau

## 17.1 Bases et indicateurs

Superviser, c'est mesurer dans le temps pour distinguer une panne d'une variation normale. On observe les **compteurs** (paquets, erreurs, files), les **états** (up/down, voisinage, sessions) et les **journaux**. Une baseline de 7 à 14 jours sert de référence avant de fixer des seuils d'alerte.

| Famille | Commande IOS | Question posée |
|---|---|---|
| Disponibilité | `show ip interface brief` | Quelles interfaces sont down ? |
| Erreurs | `show interfaces counters errors` | Y a-t-il CRC, collisions, drops ? |
| Charge | `show processes cpu history` | Le CPU est-il saturé en continu ? |
| Journaux | `show logging` | Quels événements récents ? |

⚠️ Une alerte sans baseline ni corrélation devient du bruit : documentez le seuil, la fréquence et l'action attendue.

## 17.2 SNMP

SNMPv2c utilise une *community* qui agit comme mot de passe en clair : `snmp-server community public RO 10` limite la lecture aux gestionnaires autorisés par l'ACL 10. `snmp-server location` et `snmp-server contact` renseignent les inventaires ; `snmp-server host 192.168.10.50 traps public` envoie les traps au collecteur.

```bash
R1(config)# access-list 10 permit 192.168.10.50
R1(config)# snmp-server community public RO 10
R1(config)# snmp-server location Labo Reseau
R1(config)# snmp-server contact admin@tp.lan
R1(config)# snmp-server enable traps
R1(config)# snmp-server host 192.168.10.50 traps public
R1# show snmp
```

Pour la production, SNMPv3 (`snmp-server user monitoring v3 auth sha AuthPass priv aes 128 PrivPass`) ajoute authentification et chiffrement. Packet Tracer ne prend en charge qu'une partie de la syntaxe v3.

## 17.3 Syslog et journaux

```bash
R1(config)# service timestamps log datetime msec
R1(config)# logging buffered 8192 informational
R1(config)# logging host 192.168.10.50
R1(config)# logging trap informational
R1# show logging
R1# clear logging
```

`logging buffered` conserve les messages en RAM (perdus au redémarrage), tandis que `logging host` les envoie à un serveur Syslog externe : c'est lui qui fait foi en cas de reboot. Les niveaux vont de `emergencies` (0) à `debugging` (7) ; `informational` (6) est un bon compromis. ⚠️ Le trafic Syslog en UDP n'est pas fiable ni chiffré : ne journalisez pas de secrets.

## 17.4 CPU, mémoire et interfaces

```bash
R1# show processes cpu history
R1# show processes cpu sorted
R1# show memory statistics
R1# show interfaces counters errors
R1# clear counters GigabitEthernet0/0
```

`show processes cpu history` affiche un graphe sur 60 secondes, 60 minutes et 72 heures : une courbe plates à 90 % indique une boucle ou un processus qui fuit. `show memory statistics` montre la mémoire libre et le plus grand bloc contigu. Dans `show interfaces counters errors`, surveillez `CRC`, `alignment`, `input errors` et `output drops` : des CRC croissants évoquent un câble, une vitesse ou un duplex incorrects. `clear counters` remet les compteurs à zéro pour mesurer une fenêtre précise.

## 17.5 NetFlow/IPFIX en aperçu

NetFlow et IPFIX résument les flux (5-tuple source/destination/ports/protocole, octets, durée) sans conserver chaque paquet : c'est la source idéale pour les graphiques de trafic et la détection d'anomalies.

```bash
R1(config)# ip flow-export destination 192.168.10.50 9995
R1(config)# ip flow-export version 9
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip flow ingress
R1# show ip flow export
```

Le collecteur écoute en UDP/9995. Selon le modèle d'image IOS dans Packet Tracer, ces commandes peuvent être refusées : dans ce cas, contentez-vous de la théorie et appuyez la supervision sur SNMP et Syslog. Sur un lien très chargé, échantillonnez les flux plutôt que de tout exporter.

## 17.6 Mode Simulation de Packet Tracer

Le mode **Simulation** (bouton en bas à droite) fige le temps et représente chaque PDU comme une enveloppe. Cliquez sur **Add PDU**, choisissez le protocole (ICMP, HTTP, DHCP, DNS), puis **Capture / Forward** ou **Auto Capture Play**. La liste des événements et l'onglet **OSI Model** montrent l'en-tête traité à chaque couche : c'est le meilleur moyen de voir une requête ARP précéder un ping ou un échange TLS succéder au TCP three-way handshake.

Revenez en **Realtime** pour que les compteurs et les journaux avancent normalement. Les filtres d'affichage permettent de ne garder qu'un protocole afin de ne pas noyer l'analyse.

## 17.7 Lab Packet Tracer

**Topologie** : R1 (2911) `G0/0 = 192.168.10.1/24` vers SW1 (2960), PC1 `192.168.10.10` et Server1 `192.168.10.50` (services Syslog, SNMP et HTTP activés dans l'onglet Services). Le PC1 génère des requêtes HTTP vers le serveur.

Configuration complète de R1 :

```bash
configure terminal
hostname R1
service timestamps log datetime msec
username admin secret Cisco123
logging buffered 8192 informational
logging host 192.168.10.50
logging trap informational
access-list 10 permit 192.168.10.50
snmp-server community public RO 10
snmp-server location Labo Reseau
snmp-server contact admin@tp.lan
snmp-server enable traps
snmp-server host 192.168.10.50 traps public
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
write memory
```

Configuration de SW1 : `vlan 10`, `interface range Fa0/1-3` puis `switchport access vlan 10`, et `interface Gi0/1` avec `switchport access vlan 10`. Sur le Server1, activez **HTTP**, **SYSLOG** et **SNMP**, avec la community `public`.

Vérifications et résultats attendus après `ping 192.168.10.50` depuis PC1 :

```text
R1# show logging
Syslog logging: enabled
  Buffer logging: enabled, level informational
  Logging to 192.168.10.50, level informational
R1# show snmp
Location: Labo Reseau
Contact: admin@tp.lan
R1# show interfaces counters errors
GigabitEthernet0/0
  CRC: 0, alignment: 0, input errors: 0, output drops: 0
R1# show processes cpu history
  CPU utilization for five seconds: 2%/0%; one minute: 1%; five minutes: 1%
```

En mode Simulation, ajoutez une PDU HTTP du PC1 vers le serveur : la liste d'événements doit montrer ARP si la table est vide, puis ICMP ou TCP/HTTP selon le protocole choisi.

## 17.8 Alertes, baseline et vie privée

| Signal | Seuil indicatif | Action |
|---|---|---|
| CRC qui augmentent | > 0 sur 5 minutes | Vérifier câble, vitesse, duplex |
| CPU soutenu | > 80 % sur 10 minutes | Identifier le processus, capturer un snapshot |
| Erreurs d'authentification | Pic au-dessus de la baseline | Corréler `show logging` et la source |
| Perte de traps Syslog | Aucun message reçu | Tester la route vers le collecteur |

Les captures et les flux NetFlow contiennent des adresses et des métadonnées personnelles : limitez la rétention, restreignez l'accès aux fichiers et aux collecteurs, et anonymisez les adresses quand ce n'est pas utile à l'enquête. Une supervision respectueuse de la vie privée collecte le minimum nécessaire pour répondre à une question précise.

---

[← 16. TLS, PKI et certificats](16-tls-pki.md) · [Sommaire](../README.md) · [18. IPv6 : adressage, SLAAC, DHCPv6 →](../04-avance/18-ipv6.md)
