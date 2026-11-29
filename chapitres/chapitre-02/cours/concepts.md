# 02. Concepts clés — Ethernet, adresses MAC et ARP

## 1. La trame Ethernet

Ethernet est la technologie de couche 2 la plus utilisée sur les réseaux locaux (LAN). Elle décrit la mise en trame des données et l'accès au support (CSMA/CD historiquement, IEEE 802.3). Une trame Ethernet II contient les champs suivants :

| Champ | Taille | Rôle |
|---|---|---|
| Préambule + SFD | 8 octets | Synchronisation de la réception |
| Adresse MAC destination | 6 octets | Identifie le ou les destinataires sur le lien |
| Adresse MAC source | 6 octets | Identifie l'émetteur sur le lien |
| Type (EtherType) | 2 octets | Indique le protocole de couche 3 encapsulé, par exemple `0x0800` pour IPv4 |
| Données (payload) | 46 à 1500 octets | Contient le paquet IP |
| FCS | 4 octets | Contrôle de redondance cyclique (CRC) |

⚠️ La taille maximale de la charge utile est de 1500 octets : c'est le **MTU** Ethernet. Une trame plus petite est complétée par du remplissage (padding) pour atteindre 64 octets minimum hors préambule.

## 2. L'adresse MAC

L'adresse MAC (Media Access Control) fait 48 bits, soit 6 octets, écrits en hexadécimal : `00:1B:21:3C:4D:5E`. Les 24 premiers bits identifient le constructeur (OUI, quantité allouée par l'IEEE) et les 24 suivants sont le numéro de série de l'interface.

| Type d'adresse | Caractéristique | Exemple |
|---|---|---|
| Unicast | Bit de multicast à 0, désigne une seule interface | `00:1B:21:3C:4D:5E` |
| Multicast | Désigne un groupe d'interfaces | `01:00:5E:00:00:FB` |
| Broadcast | Tous les bits à 1 | `FF:FF:FF:FF:FF:FF` |

Une adresse MAC est locale au lien : elle change à chaque saut routeur. Une adresse IP est logique et de bout en bout.

## 3. Hub, switch et domaines

| Équipement | Domaine de collision | Domaine de broadcast | Comportement |
|---|---|---|---|
| Hub (concentrateur) | Unique pour tous les ports | Unique | Répète les bits sur tous les ports, sans filtrage |
| Switch 2960 | Un par port | Unique par VLAN | Apprend les MAC, filtre et transmet vers le port connu |
| Routeur | Un par interface | Un par interface | Ne transmet pas les broadcasts entre interfaces |

Le switch construit sa **table d'adresses MAC** (CAM table) en observant l'adresse source des trames arrivantes. Si le destinataire est inconnu, il inonde la trame sur tous les ports du même VLAN, sauf le port d'entrée : c'est l'**unknown unicast flooding**.

⚠️ Un broadcast ARP ou DHCP est diffusé à tous les ports du VLAN : le broadcast n'est pas filtré par un switch de niveau 2.

## 4. Le protocole ARP

ARP (Address Resolution Protocol, RFC 826) résout une adresse IPv4 de la couche 3 en adresse MAC de la couche 2 sur un lien local. Chaque hôte maintient un **cache ARP** associant IP, MAC et type d'entrée (dynamic ou static).

1. L'hôte cherche l'IP cible dans son cache ARP.
2. S'il ne la trouve pas, il diffuse une **ARP Request** (broadcast `FF:FF:FF:FF:FF:FF`) : « qui possède 192.168.1.20 ? »
3. Le propriétaire répond par une **ARP Reply** unicast contenant son adresse MAC.
4. L'hôte mémorise la correspondance dans son cache pour quelques minutes.

⚠️ ARP ne s'utilise que dans un même réseau local. Pour une destination distante, on résout l'adresse MAC de la **passerelle par défaut**, pas celle de la destination finale.

## 5. Commandes d'observation Cisco IOS

Sur un switch Cisco 2960, `show mac address-table` affiche l'apprentissage des adresses MAC par port et par VLAN. `show arp` affiche le cache ARP de l'interface de gestion (Vlan1). Ces deux tables sont temporaires et peuvent être vidées respectivement avec `clear mac address-table dynamic` et `clear arp-cache`.
