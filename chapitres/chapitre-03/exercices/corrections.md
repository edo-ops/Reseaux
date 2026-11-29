# 03. Corrections détaillées des exercices

## Exercice 1 — Conversion binaire

a. `172` = `10101100`, `16` = `00010000`, `0` = `00000000`, `0` = `00000000`. Écriture complète : `10101100.00010000.00000000.00000000`.

b. `/27` = 27 bits à 1 puis 5 bits à 0 : `11111111.11111111.11111111.11100000`, soit `255.255.255.224`.

c. 2^(32-27) = 2^5 = 32 adresses au total, dont 30 hôtes utilisables (on retire l'adresse réseau et le broadcast).

⚠️ Une erreur fréquente consiste à retenir 32 hôtes pour un /27 : il y en a 30.

## Exercice 2 — Calcul de sous-réseau

Le masque `/26` vaut `255.255.255.192`, dont le dernier octet `11000000` laisse 6 bits d'hôtes.

a. `130` en binaire = `10000010` ; ET avec `11000000` donne `10000000` = 128. Réseau : `192.168.1.128/26`.

b. Bits hôtes mis à 1 : `10111111` = 191. Broadcast : `192.168.1.191`.

c. Hôtes utilisables : `192.168.1.129` à `192.168.1.190`, soit 62 adresses.

d. Un `/24` contient 2^(26-24) = 4 sous-réseaux `/26` : `.0`, `.64`, `.128` et `.192`.

## Exercice 3 — Classes, CIDR et RFC 1918

a. `172.16.5.4` appartient à la classe B (premier octet entre 128 et 191), avec le masque par défaut `/16` (`255.255.0.0`).

b. Le `/12` indique que 12 bits sont réservés à la partie réseau : `172.16.0.0/12` couvre `172.16.0.0` à `172.31.255.255`. C'est le CIDR : la longueur du préfixe est explicite et ne dépend pas de la classe.

c. `10.0.0.0/8`, `172.16.0.0/12` et `192.168.0.0/16`.

d. Un lien point à point ne nécessite que deux adresses IP. Le `/30` fournit exactement deux hôtes utilisables, ce qui évite de gaspiller des adresses par rapport à un /24.

## Exercice 4 — VLSM et conflits

1. Plan possible (du plus grand au plus petit) :

| Réseau | Masque | Broadcast | Hôtes utilisables | Usage |
|---|---|---|---|---|
| 192.168.10.0/26 | 255.255.255.192 | 192.168.10.63 | .1 à .62 | LAN 1 (50 hôtes) |
| 192.168.10.64/26 | 255.255.255.192 | 192.168.10.127 | .65 à .126 | LAN 2 (50 hôtes) |
| 192.168.10.128/27 | 255.255.255.224 | 192.168.10.159 | .129 à .158 | LAN 3 (20 hôtes) |
| 192.168.10.160/30 | 255.255.255.252 | 192.168.10.163 | .161 et .162 | Lien 1 |
| 192.168.10.164/30 | 255.255.255.252 | 192.168.10.167 | .165 et .166 | Lien 2 |

Une autre répartition respectant les tailles et l'absence de chevauchement est acceptable.

2. Le plan proposé est **invalide** : `192.168.10.100/27` n'est pas une adresse réseau. Un bloc /27 commence à un multiple de 32 : `.96`, `.128`, `.160`... L'adresse `.100` appartient au bloc `192.168.10.96/27` (de `.96` à `.127`), qui chevauche le bloc `.64/26` (`.64` à `.127`). IOS refuserait de configurer cette adresse avec ce masque.

## Exercice 5 — Configuration IOS et vérification

```cisco
Router> enable
Router# configure terminal
Router(config)# hostname R1
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# description Lien /30 vers R2
R1(config-if)# ip address 10.0.12.1 255.255.255.252
R1(config-if)# no shutdown
R1(config-if)# end
R1# show ip interface gigabitEthernet 0/0
R1# show ip interface brief
R1# show ip route static
```

Dans la sortie de `show ip interface gigabitEthernet 0/0`, on doit lire `Internet address is 10.0.12.1/30`, `Broadcast address is 255.255.255.255` (broadcast limité ou sous-réseau selon l'IOS) et l'état `up/up`. `show ip route static` n'affiche que les routes avec le code `S`.
