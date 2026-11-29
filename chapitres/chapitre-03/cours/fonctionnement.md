# 03. Fonctionnement détaillé — calcul de sous-réseaux et configuration IOS

## 1. Calcul d'un sous-réseau avec un masque

Pour trouver le réseau d'une adresse, on effectue un **ET bit à bit** entre l'adresse IP et son masque.

Exemple avec `192.168.1.130/26` (masque `255.255.255.192`, soit `11000000` dans le dernier octet) :

| Élément | Dernier octet en binaire | Décimal |
|---|---|---|
| Adresse IP | 10000010 | 130 |
| Masque | 11000000 | 192 |
| Réseau (ET) | 10000000 | 128 |
| Broadcast (bits hôtes à 1) | 10111111 | 191 |
| Premier hôte | 10000001 | 129 |
| Dernier hôte | 10111110 | 190 |

⚠️ La taille d'un bloc est toujours une puissance de 2 et l'adresse réseau est multiple de cette taille. Pour un /26, les blocs sont `.0`, `.64`, `.128` et `.192`.

## 2. Découpage VLSM du TP

Le TP utilise le bloc privé `192.168.0.0/16` pour les LAN et `10.0.0.0/8` pour les liens routeur à routeur :

| Réseau | Préfixe | Adresses utilisables | Attribution |
|---|---|---|---|
| 192.168.1.0/24 | /24 | .1 à .254 | LAN de R1 |
| 192.168.2.0/24 | /24 | .1 à .254 | LAN de R2 |
| 192.168.3.0/24 | /24 | .1 à .254 | LAN de R3 |
| 10.0.12.0/30 | /30 | .1 et .2 | Lien R1-R2 |
| 10.0.23.0/30 | /30 | .1 et .2 | Lien R2-R3 |

## 3. Configuration des adresses sur les routeurs

```cisco
Router> enable
Router# configure terminal
Router(config)# hostname R1
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# description Lien point a point vers R2
R1(config-if)# ip address 10.0.12.1 255.255.255.252
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface gigabitEthernet 0/1
R1(config-if)# description LAN 192.168.1.0/24
R1(config-if)# ip address 192.168.1.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
R1# copy running-config startup-config
```

La commande `ip address` accepte le masque décimal pointé : la notation `/30` n'est pas acceptée directement dans cette commande.

`show ip interface` précise le masque, l'état de l'interface, la présence d'un ACL et les redirections ICMP ; `show ip interface brief` donne une synthèse utile pour un dépannage rapide.

⚠️ Le masque `255.255.255.252` correspond à /30. Une saisie `255.255.255.250` serait refusée par IOS car les bits d'un masque doivent être contigus.

## 4. Routes nécessaires entre les LAN

Les réseaux directement connectés apparaissent automatiquement dans la table de routage avec le code `C`. Les réseaux distants nécessitent des routes statiques :

```cisco
R1(config)# ip route 192.168.2.0 255.255.255.0 10.0.12.2
R1(config)# ip route 192.168.3.0 255.255.255.0 10.0.12.2
R1(config)# ip route 10.0.23.0 255.255.255.252 10.0.12.2
```

Les vérifications se font avec `show ip route static` puis `ping 192.168.3.10` depuis R1.

R2 possède des interfaces dans les trois réseaux (`192.168.2.0/24`, `10.0.12.0/30`, `10.0.23.0/30`) : il n'a besoin d'aucune route statique pour ces destinations. R3 dispose des routes réciproques vers `192.168.1.0/24`, `192.168.2.0/24` et `10.0.12.0/30` via `10.0.23.1`.

## 5. Vérification de bout en bout

| Commande IOS | Attendu |
|---|---|
| `show ip interface brief` | Toutes les interfaces utilisées en `up/up` |
| `show ip route` | Codes `C` pour les réseaux connectés, `S` pour les statiques |
| `ping 10.0.12.2` depuis R1 | 5/5, valide le lien /30 |
| `ping 192.168.3.10` depuis PC1 | 5/5, valide le plan VLSM et les routes |

⚠️ Un `ping` qui échoue entre PC1 et PC3 peut venir d'un masque erroné, d'une passerelle absente ou d'une route statique manquante. Vérifiez d'abord les interfaces, puis la table de routage, puis les PC.
