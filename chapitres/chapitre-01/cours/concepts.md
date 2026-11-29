# 01. Concepts clés — introduction aux réseaux et modèles OSI/TCP-IP

## 1. Qu'est-ce qu'un réseau informatique ?

Un réseau informatique est un ensemble d'équipements interconnectés qui partagent des ressources et des données selon des règles communes appelées protocoles. Les équipements terminaux (PC, serveurs, imprimantes) sont des **hôtes** ; les équipements intermédiaires (switchs, routeurs, points d'accès) assurent le transport.

| Équipement | Rôle principal | Couche OSI dominante |
|---|---|---|
| PC, serveur | Génère ou reçoit les données applicatives | 7, 6, 5 |
| Switch 2960 | Commutateur de niveau 2, transmet des trames | 2 |
| Routeur 1941/2911 | Route des paquets entre réseaux IP | 3 |
| Câble Cuivre RJ-45 | Support physique de la liaison | 1 |

⚠️ Un switch ne « crée » pas des réseaux IP : il interconnecte des hôtes dans un même domaine de broadcast. Le routeur sépare ces domaines et relie les réseaux.

## 2. Les modèles de référence

Le modèle **OSI** (Open Systems Interconnection, ISO 7498) comporte 7 couches. Le modèle **TCP-IP** (RFC 1122) en comporte 4 et correspond à la pile réelle utilisée par Cisco IOS et Internet.

| OSI | Couche | PDU | Exemple de protocole |
|---|---|---|---|
| 7 | Application | Données | HTTP, DNS, FTP |
| 6 | Présentation | Données | TLS, JPEG, ASCII |
| 5 | Session | Données | NetBIOS, RPC |
| 4 | Transport | Segment (TCP) / Datagramme (UDP) | TCP, UDP |
| 3 | Réseau | Paquet | IP, ICMP, ARP |
| 2 | Liaison de données | Trame | Ethernet, HDLC, PPP |
| 1 | Physique | Bits | RJ-45, fibre, radio |

| TCP-IP | Correspondance OSI | Protocoles fréquents |
|---|---|---|
| Application | 5, 6 et 7 | HTTP, DNS, DHCP, SMTP |
| Transport | 4 | TCP, UDP |
| Internet | 3 | IP, ICMP, ARP |
| Accès réseau | 1 et 2 | Ethernet, Wi-Fi, PPP |

⚠️ ARP est souvent classé en couche 2 ou 3 selon les ouvrages : retenez qu'il résout une adresse IPv4 en adresse MAC sur un lien local.

## 3. Encapsulation et désencapsulation

À l'émission, chaque couche ajoute son en-tête : données → segment TCP → paquet IP → trame Ethernet → bits. À la réception, l'ordre inverse est appliqué : c'est la **désencapsulation**. Chaque équipement intermédiaire ne lit que les couches qui le concernent : le switch lit la trame (couche 2), le routeur lit le paquet IP (couche 3) avant de construire une nouvelle trame.

## 4. Adresses et identification

- L'adresse **MAC** (48 bits) identifie l'interface physique sur un lien local.
- L'adresse **IPv4** (32 bits) identifie une interface dans un réseau logique.
- Le **masque** sépare la partie réseau de la partie hôte de l'adresse IP.
- La **passerelle par défaut** est le routeur à utiliser pour atteindre un réseau externe.

⚠️ Une adresse IP est attribuée à une **interface**, pas à un équipement entier. Un routeur possède donc plusieurs adresses IP.

## 5. Le CLI Cisco IOS

Le système IOS (Internetwork Operating System) offre plusieurs modes :

| Mode | Invite | Usage principal |
|---|---|---|
| User EXEC | `R1>` | Observations sans modification |
| Privileged EXEC | `R1#` | Commandes `show`, `debug`, `copy` |
| Global configuration | `R1(config)#` | Configuration globale |
| Interface configuration | `R1(config-if)#` | Configuration d'une interface |

La commande `enable` passe en mode privilégié, `configure terminal` en configuration globale, `exit` recule d'un niveau et `end` revient en mode privilégié. `show running-config` affiche la configuration active en RAM.

⚠️ Toute modification en configuration globale n'est pas automatiquement conservée après redémarrage : utilisez `copy running-config startup-config` (ou `write memory`).

## 6. Packet Tracer

Packet Tracer est un simulateur Cisco : on y dépose des routeurs 1941/2911, des switchs 2960, des PC et des serveurs, puis on les relie avec les câbles appropriés. Le mode **CLI** des équipements reproduit fidèlement les commandes IOS ; le mode **Realtime** exécute la topologie et le mode **Simulation** visualise les PDU couche par couche.
