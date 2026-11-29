# 02. Corrections détaillées des exercices

## Exercice 1 — Structure d'une trame

a. Préambule et SFD (8 octets), adresse MAC destination (6), adresse MAC source (6), EtherType (2), données de 46 à 1500 octets, FCS (4). On compte souvent six champs en séparant le préambule du SFD ; l'essentiel est de retenir la place des adresses MAC et du FCS.

b. `0x0800` indique une charge utile IPv4. Le valeur `0x0806` correspond à ARP.

c. La trame Ethernet doit mesurer au minimum 64 octets du champ destination au FCS afin que la détection de collision fonctionne correctement sur les anciens réseaux partagés. Le remplissage (padding) garantit cette taille minimale.

## Exercice 2 — Hub, switch et domaines

1. Le hub impose **un seul domaine de collision** partagé par ses 4 ports. Le switch 2960 possède **24 domaines de collision**, un par port (en duplex intégral, les collisions y sont même supprimées).
2. Sans VLAN ni routeur, l'ensemble hub et switch forme **un seul domaine de broadcast**.
3. L'adresse étant inconnue, le switch inonde la trame vers tous les ports du même VLAN, sauf le port d'entrée. C'est le *unknown unicast flooding*.

⚠️ Remplacer un hub par un switch réduit les collisions mais ne réduit pas le domaine de broadcast : seul un routeur ou la création de VLAN associés à du routage le sépare.

## Exercice 3 — Résolution ARP

1. PC1 compare son IP et celle de PC2 avec son masque : même réseau, pas de passerelle.
2. PC1 cherche `192.168.1.20` dans son cache ARP. Absent, il émet une ARP Request en broadcast. Adresse MAC source = celle de PC1 (`0001.6440.1234`), destination = `FF:FF:FF:FF:FF:FF`.
3. Le switch inonde la requête ; seul PC2 reconnaît son adresse IP. PC2 répond par une ARP Reply unicast : source = `0002.1745.5678`, destination = `0001.6440.1234`.
4. PC1 mémorise la correspondance `192.168.1.20` → `0002.1745.5678`. La table MAC du switch contient désormais PC1 sur `Fa0/1` et PC2 sur `Fa0/2`.

## Exercice 4 — Interprétation d'une table MAC

a. Deux adresses MAC différentes sont associées au même port `FastEthernet0/1`. Cela indique soit deux hôtes derrière un hub ou un switch non géré, soit un déplacement récent d'un hôte, soit une tentative d'usurpation d'adresse MAC.

b. Sur SW1 :

```cisco
SW1# show mac address-table address 0001.6440.1234
SW1# show arp
```

`show arp` associe les adresses IP aux adresses MAC vues sur l'interface `Vlan1`.

c. Activer la sécurité de port sur l'interface d'accès :

```cisco
SW1(config)# interface fastEthernet 0/1
SW1(config-if)# switchport port-security
SW1(config-if)# switchport port-security maximum 1
SW1(config-if)# switchport port-security violation shutdown
```

Le port passe en `err-disabled` en cas de violation ; l'administrateur doit alors appliquer `shutdown` puis `no shutdown` après avoir corrigé le câblage.

## Exercice 5 — ARP et passerelle

1. L'hôte résout **l'adresse MAC de la passerelle** `192.168.10.1`. Le serveur est sur un autre réseau : la trame Ethernet ne peut pas le joindre directement. La trame est donc envoyée au routeur, qui reconstruit une trame sur son autre interface.
2. Le cache contient la correspondance `192.168.10.1` → adresse MAC de `GigabitEthernet0/0` du routeur. L'adresse IP du serveur n'apparaît pas dans le cache ARP de l'hôte.
3. Avec le masque `255.255.0.0`, le PC considère `192.168.20.x` comme local. Il émet une ARP Request pour l'adresse du serveur, qui ne répond pas puisqu'il est sur un autre domaine de broadcast : le `ping` échoue par `Request timed out`.
