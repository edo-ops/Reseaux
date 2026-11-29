# 03. Concepts clés — adressage IPv4, masques et subnetting

## 1. Structure d'une adresse IPv4

Une adresse IPv4 fait 32 bits, répartis en 4 octets écrits en décimal pointé : `192.168.10.1`. Chaque octet prend une valeur de 0 à 255. La partie réseau identifie le lien, la partie hôte identifie l'interface sur ce lien.

| Octet | Valeur binaire | Valeur décimale |
|---|---|---|
| 1 | 11000000 | 192 |
| 2 | 10101000 | 168 |
| 3 | 00001010 | 10 |
| 4 | 00000001 | 1 |

Les puissances de 2 utiles sont : 128, 64, 32, 16, 8, 4, 2, 1. Pour convertir `168` : 128 + 32 + 8 = 168, soit `10101000`.

⚠️ L'adresse `192.168.10.0` désigne le réseau et `192.168.10.255` le broadcast : ces deux adresses ne peuvent pas être attribuées à une interface dans un /24.

## 2. Le masque de sous-réseau

Le masque est une suite de bits à 1 suivie de bits à 0. Les bits à 1 correspondent à la partie réseau, les bits à 0 à la partie hôte.

| Notation CIDR | Masque décimal | Nombre d'adresses | Hôtes utilisables |
|---|---|---|---|
| /8 | 255.0.0.0 | 16 777 216 | 16 777 214 |
| /16 | 255.255.0.0 | 65 536 | 65 534 |
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /30 | 255.255.255.252 | 4 | 2 |

La taille de la plage vaut 2^(32 - préfixe). Le nombre d'hôtes utilisables est cette valeur moins 2 (réseau et broadcast), sauf pour un /31 utilisé sur des liens point à point selon le RFC 3021.

⚠️ Un /30 n'offre que 2 adresses d'hôtes : c'est le format idéal pour un lien point à point entre deux routeurs, mais il ne peut pas accueillir un LAN entier.

## 3. Classes historiques et CIDR

| Classe | Premier octet | Plage | Masque par défaut |
|---|---|---|---|
| A | 1 à 126 | 1.0.0.0 à 126.255.255.255 | /8 |
| B | 128 à 191 | 128.0.0.0 à 191.255.255.255 | /16 |
| C | 192 à 223 | 192.0.0.0 à 223.255.255.255 | /24 |
| D | 224 à 239 | Multicast | Aucun |
| E | 240 à 255 | Réservé | Aucun |

Le **CIDR** (Classless Inter-Domain Routing, RFC 4632) remplace la logique de classe par un préfixe explicite `/n`. `172.16.0.0/12` n'est donc pas un réseau de classe B `/16` : il couvre une plage plus large. Le **VLSM** (Variable Length Subnet Mask) consiste à découper un réseau avec des masques de longueurs différentes selon les besoins de chaque lien.

## 4. Espaces privés RFC 1918

| Plage | Bloc CIDR | Nombre d'adresses |
|---|---|---|
| 10.0.0.0 à 10.255.255.255 | 10.0.0.0/8 | 16 777 216 |
| 172.16.0.0 à 172.31.255.255 | 172.16.0.0/12 | 1 048 576 |
| 192.168.0.0 à 192.168.255.255 | 192.168.0.0/16 | 65 536 |

Ces adresses ne sont pas routées sur Internet et peuvent être utilisées librement dans un réseau privé. Le NAT permet ensuite de traduire ces adresses en adresse publique.

## 5. Adresses spéciales

| Adresse | Rôle |
|---|---|
| 0.0.0.0 | Réseau par défaut, ou adresse non attribuée |
| 127.0.0.1 | Boucle locale (loopback) |
| 169.254.0.0/16 | Link-local attribué automatiquement en cas d'échec DHCP |
| 255.255.255.255 | Broadcast limité |
| 224.0.0.0/4 | Multicast |

⚠️ Sur un routeur Cisco, une interface loopback (`interface loopback 0`) reste `up/up` même si aucun câble n'est branché : elle sert couramment aux tests et aux identifiants de routage.
