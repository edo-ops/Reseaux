# 01. Corrections détaillées des exercices

## Exercice 1 — Couches et PDU

| Situation | Couche OSI | PDU |
|---|---|---|
| a. Requête ICMP générée par PC1 | 3 (Réseau) | Paquet (ICMP est transporté dans IP) |
| b. Commutation par SW1 | 2 (Liaison de données) | Trame |
| c. Choix de l'interface de sortie par R1 | 3 (Réseau) | Paquet |
| d. Signal sur le câble cuivre | 1 (Physique) | Bits |

Le protocole ICMP est encapsulation dans un paquet IP ; on parle donc de paquet et non de segment. La PDU « bits » correspond à la transmission électrique sur le support.

## Exercice 2 — Encapsulation

Sur le segment **PC1-SW1** : adresse MAC source = carte réseau de PC1, adresse MAC destination = `GigabitEthernet0/0` de R1 (la passerelle). Sur le segment **R1-PC2** : adresse MAC source = `GigabitEthernet0/1` de R1, adresse MAC destination = carte réseau de PC2.

L'adresse MAC de destination change car une trame Ethernet est locale à un lien physique. Le routeur retire la trame reçue, consulte la table de routage, puis construit une nouvelle trame adaptée au lien de sortie. Les adresses IP source (`192.168.10.10`) et destination (`192.168.20.10`) restent inchangées de bout en bout.

## Exercice 3 — Modes du CLI IOS

```cisco
Router> enable
Router# configure terminal
Router(config)# hostname R1
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
R1# copy running-config startup-config
```

`enable` ouvre le mode privilégié, `configure terminal` le mode de configuration globale, `interface` le mode de configuration d'interface. `no shutdown` active l'interface. Sans `copy running-config startup-config` (ou `write memory`), la configuration disparaît au redémarrage.

## Exercice 4 — Interprétation de `show ip interface brief`

a. `GigabitEthernet0/0` est `up/down` : le câble est branché (couche 1 active) mais le protocole de couche 2 ne négocie pas. Causes possibles : câble incompatible, port du switch éteint, vitesse ou duplex incohérents. Vérifier `show interfaces gigabitEthernet 0/0`, le port `FastEthernet0/2` de SW1 et remplacer le câble si nécessaire.

b. `GigabitEthernet0/1` est `administratively down/down` : l'interface a été désactivée par la commande `shutdown`.

c. Corrections :

```cisco
R1# configure terminal
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# duplex auto
R1(config-if)# speed auto
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface gigabitEthernet 0/1
R1(config-if)# ip address 192.168.20.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
```

Après correction, attendre quelques secondes puis relancer `show ip interface brief` : les deux lignes doivent afficher `up/up`.

## Exercice 5 — Modèles et protocoles

a. TCP-IP : Application (OSI 5, 6, 7), Transport (OSI 4), Internet (OSI 3), Accès réseau (OSI 1 et 2).

b. ARP résout l'adresse IPv4 de la passerelle en adresse MAC. Sans cette résolution, PC1 ne peut pas construire la trame Ethernet à envoyer au routeur, même s'il connaît l'adresse IP de destination finale.

c. Deux causes probables : passerelle par défaut absente ou erronée (`192.168.10.1` attendu), ou masque de sous-réseau incorrect qui fait croire à PC1 que PC2 est sur le même réseau local (PC1 tente alors un ARP direct vers `192.168.20.10`). Vérifier aussi l'adresse IP de PC1 et le câblage vers SW1.
