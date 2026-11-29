# Exercices — VLAN et trunk 802.1Q

Répondez par écrit ou directement dans Packet Tracer. Les corrigés détaillés se trouvent dans [corrections.md](corrections.md).

## Exercice 1 — Domaines de diffusion

Un commutateur 2960 possède 24 ports, tous dans le VLAN 1. Vous créez les VLAN 10 et 20 et placez 6 ports dans chacun ; les 12 autres restent dans le VLAN 1.

1. Combien y a-t-il de domaines de diffusion après la modification ?
2. Une broadcast émise par un PC du VLAN 10 atteint-elle les ports du VLAN 20 ?
3. Que faut-il ajouter pour qu'un PC du VLAN 10 puisse ping un PC du VLAN 20 ?

## Exercice 2 — Champs du tag 802.1Q

Une trame EQ entrante a pour EtherType `0x0800`. Après traitement par un trunk 802.1Q, l'EtherType vaut `0x8100`.

1. Que signifie `0x8100` ?
2. Donnez la taille et le rôle des champs TPID, PCP, DEI et VID.
3. Quel est le VID maximum utilisable et pourquoi ?

## Exercice 3 — Access ou trunk

Pour chaque situation, indiquez le mode à configurer et justifiez en une phrase :

1. Port `G0/5` relié à une imprimante du VLAN 20.
2. Port `G0/6` reliant deux commutateurs et transportant les VLAN 10, 20 et 30.
3. Port `G0/7` relié à un PC qui envoie des trames non taguées.

Écrivez les trois séquences de commandes IOS correspondantes.

## Exercice 4 — Erreur de VLAN natif

Sur SW1, le trunk a `switchport trunk native vlan 1`. Sur SW2, il a `switchport trunk native vlan 99`. Les VLAN 10 et 20 sont correctement créés et autorisés des deux côtés.

1. Décrivez ce qui se passe pour une trame non taguée reçue sur le trunk de SW2.
2. Quelle commande `show` permet de repérer rapidement l'incohérence ?
3. Donnez la correction à appliquer sur SW2.

## Exercice 5 — Diagnostic de ping

Dans la topologie du TP 01, PC1 (192.168.10.10) ne ping pas PC3 (192.168.10.11). Les adresses IP sont correctes et les câbles sont branchés comme indiqué.

Proposez une démarche structurée en cinq étapes, en nommant précisément les commandes IOS (`show`) à exécuter sur SW1 et SW2 et l'action corrective correspondant à chaque hypothèse.
