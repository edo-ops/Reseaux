# 02. Exercices — questions (sans corrigé)

Répondez par écrit avant de consulter le fichier `corrections.md`.

## Exercice 1 — Structure d'une trame

a. Citez les cinq champs principaux d'une trame Ethernet II et leur taille.
b. Quelle valeur d'EtherType correspond à IPv4 ?
c. Pourquoi une charge utile inférieure à 46 octets est-elle complétée par du remplissage ?

## Exercice 2 — Hub, switch et domaines

Dans une topologie comprenant un hub à 4 ports et un switch 2960 à 24 ports :

1. Combien y a-t-il de domaines de collision de chaque côté ?
2. Combien y a-t-il de domaines de broadcast si aucun VLAN ni routeur n'est configuré ?
3. Que se passe-t-il lorsqu'une trame dont l'adresse MAC destination est inconnue arrive sur le switch ?

## Exercice 3 — Résolution ARP

PC1 (`192.168.1.10/24`) envoie un `ping` vers PC2 (`192.168.1.20/24`). Décrivez les quatre étapes de la résolution ARP et indiquez les adresses MAC source et destination de la ARP Request puis de la ARP Reply.

## Exercice 4 — Interprétation d'une table MAC

La sortie suivante est observée sur SW1 :

```cisco
Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
   1    0001.6440.1234    DYNAMIC     Fa0/1
   1    0002.1745.5678    DYNAMIC     Fa0/1
   1    00d0.58ee.9abc    DYNAMIC     Fa0/3
```

a. Quelle anomalie apparaît sur `FastEthernet0/1` ?
b. Quelles commandes IOS permettent de confirmer la correspondance entre adresses IP et adresses MAC ?
c. Quelle mesure de sécurité peut limiter ce problème sur un port d'accès ?

## Exercice 5 — ARP et passerelle

Un PC (`192.168.10.10/24`) doit joindre un serveur situé dans `192.168.20.0/24`. La passerelle est `192.168.10.1`.

1. L'hôte résout-il l'adresse MAC du serveur ou celle de la passerelle ? Justifiez.
2. Que contiendra le cache ARP de l'hôte après le premier `ping` ?
3. Que se passe-t-il si le masque configuré sur le PC est `255.255.0.0` à la place de `255.255.255.0` ?
