# Exercices — STP et RSTP

Répondez par écrit ou directement dans Packet Tracer. Les corrigés détaillés sont dans [corrections.md](corrections.md).

## Exercice 1 — Conséquences d'une boucle

Trois commutateurs sont reliés en triangle et aucun protocole Spanning Tree n'est actif.

1. Décrivez ce qui arrive à une broadcast émise par un PC.
2. Pourquoi la table MAC devient-elle instable ?
3. Quel protocole et quelle commande IOS permettent de résoudre le problème ?

## Exercice 2 — Élection du root bridge

SW1 a la priorité 32768 et l'adresse MAC `00:11:11:11:11:11`. SW2 a la priorité 32768 et l'adresse MAC `00:22:22:22:22:22`. SW3 a la priorité 4096.

1. Quel commutateur devient root bridge et pourquoi ?
2. Que se passe-t-il si l'on retire SW3 du réseau ?
3. Quelle commande fixe la priorité de SW1 à 4096 pour le VLAN 1 ?

## Exercice 3 — Rôles des ports

Dans le triangle du TP, SW1 est la racine, SW2 a la priorité 8192 et SW3 la priorité 32768. Tous les liens ont le même coût.

1. Quels sont les rôles des ports `SW2 G0/1`, `SW3 G0/1`, `SW2 G0/2` et `SW3 G0/2` ?
2. Quel port est bloqué et dans quel état RSTP ?
3. Que deviennent ces rôles si le lien `SW1 G0/1 - SW2 G0/1` est coupé ?

## Exercice 4 — PortFast et BPDU Guard

Un commutateur dispose d'un port vers un PC utilisateur et d'un port vers un autre commutateur.

1. Sur quel(s) port(s) activez-vous `spanning-tree portfast` ? Justifiez.
2. Quelle commande désactive le port s'il reçoit un BPDU inattendu ?
3. Quel état IOS affiche après une violation, et comment réactiver le port ?

## Exercice 5 — STP ou RSTP

1. Comparez les temporiseurs et les temps de convergence de 802.1D et 802.1w.
2. Quelle commande active le mode RSTP par VLAN sur un commutateur Cisco ?
3. Pourquoi faut-il appliquer le même mode sur tous les commutateurs du domaine de couche 2 ?
