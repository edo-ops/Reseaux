# 01. Exercices — questions (sans corrigé)

Répondez par écrit avant de consulter le fichier `corrections.md`.

## Exercice 1 — Couches et PDU

Pour chacune des situations suivantes, indiquez la couche OSI concernée et la PDU correspondante :
a. PC1 génère une requête ICMP Echo Request.
b. SW1 transmet une trame vers le port où se trouve la passerelle.
c. R1 consulte sa table de routage pour choisir l'interface de sortie.
d. Le signal circule sur le câble cuivre entre PC1 et SW1.

## Exercice 2 — Encapsulation

Dans la topologie du TP-01, PC1 envoie un `ping` vers PC2. Donnez, dans l'ordre, les adresses source et destination de la trame Ethernet sur le segment PC1-SW1, puis sur le segment R1-PC2. Expliquez pourquoi l'adresse MAC de destination change.

## Exercice 3 — Modes du CLI IOS

Complétez la séquence de commandes permettant de passer de l'invite `Router>` à `R1(config-if)#`, de nommer l'équipement R1, d'attribuer `192.168.10.1/24` à `GigabitEthernet0/0` et d'activer l'interface. Indiquez ensuite la commande qui enregistre la configuration en mémoire non volatile.

## Exercice 4 — Interprétation de `show ip interface brief`

La sortie suivante est observée sur R1 :

```cisco
Interface         IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0 192.168.10.1    YES manual up                    down
GigabitEthernet0/1 unassigned      YES unset  administratively down down
```

a. Quel est le problème sur `GigabitEthernet0/0` ?
b. Quel est le problème sur `GigabitEthernet0/1` ?
c. Donnez la commande ou la série de commandes permettant de corriger chaque situation.

## Exercice 5 — Modèles et protocoles

a. Citez les quatre couches du modèle TCP-IP et leurs équivalences OSI.
b. Pourquoi le protocole ARP est-il nécessaire avant qu'un hôte envoie une trame à sa passerelle ?
c. Un `ping` vers PC2 réussit depuis R1 mais échoue depuis PC1. Citez deux causes probables liées à la configuration de PC1.
