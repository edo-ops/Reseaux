# 03. Exercices — questions (sans corrigé)

Répondez par écrit avant de consulter le fichier `corrections.md`.

## Exercice 1 — Conversion binaire

a. Convertissez `172.16.0.0` en binaire sur 32 bits.
b. Convertissez le masque `/27` en notation décimale pointée.
c. Donnez le nombre total d'adresses et le nombre d'hôtes utilisables d'un `/27`.

## Exercice 2 — Calcul de sous-réseau

Pour l'adresse `192.168.1.130/26`, déterminez :
a. L'adresse réseau.
b. L'adresse de broadcast.
c. La plage d'hôtes utilisables.
d. Le nombre de sous-réseaux /26 contenus dans le bloc `192.168.1.0/24`.

## Exercice 3 — Classes, CIDR et RFC 1918

a. À quelle classe appartient l'adresse `172.16.5.4` et quel est son masque par défaut ?
b. Que signifie le suffixe `/12` dans `172.16.0.0/12` ?
c. Citez les trois plages privées définies par la RFC 1918.
d. Pourquoi un lien point à point entre deux routeurs utilise-t-il typiquement un /30 ?

## Exercice 4 — VLSM et conflits

Un bloc `192.168.10.0/24` doit être découpé en : deux LAN de 50 hôtes chacun, un LAN de 20 hôtes et deux liens /30.

1. Proposez un plan VLSM sans chevauchement (réseau, masque, broadcast).
2. Le plan suivant est-il valable : `192.168.10.0/26`, `192.168.10.64/26`, `192.168.10.100/27`, `192.168.10.128/30` ? Justifiez.

## Exercice 5 — Configuration IOS et vérification

Écrivez la séquence de commandes IOS permettant de configurer `GigabitEthernet0/0` d'un routeur avec `10.0.12.1/30`, de l'activer, puis de vérifier le masque et l'état de l'interface. Indiquez ensuite la commande qui affiche les routes statiques uniquement.
