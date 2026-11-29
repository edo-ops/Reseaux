# Exercices — Configuration de base d'un switch Cisco IOS

Les cinq exercices ci-dessous sont à réaliser sans consulter les corrigés. Les réponses doivent être données sous forme de commandes Cisco IOS ou d'explications courtes en français.

## Exercice 1 — Modes IOS

Indiquez l'invite associée à chacun des modes suivants et la commande permettant d'y accéder depuis le mode EXEC utilisateur : EXEC privilégié, configuration globale, configuration d'interface, configuration de ligne.

## Exercice 2 — Identification et mot de passe

Écrivez la séquence de commandes Cisco IOS qui : donne le nom `SW1` au switch, désactive la résolution DNS, définit `Cisco123` comme mot de passe du mode EXEC privilégié et affiche un banner `Acces autorise uniquement` avant l'authentification.

## Exercice 3 — Comptes et lignes

Expliquez la différence entre `password Console123` sous `line console 0` et `username admin privilege 15 secret Admin123`. Quelle commande faut-il saisir sous une ligne VTY pour utiliser les comptes locaux ?

## Exercice 4 — SSH v2

Un administrateur a saisi `hostname SW1` et `ip domain-name exemple.local`, mais la commande `show ip ssh` indique que SSH est désactivé. Donnez les trois étapes de configuration encore manquantes et la commande qui limite les lignes VTY au seul protocole SSH.

## Exercice 5 — Management et sauvegarde

Le PC1 ne parvient pas à ouvrir une session SSH vers 192.168.1.2. `show ip interface brief` affiche `Vlan1 down/down` et `FastEthernet0/1 down/down`. Proposez une cause, la commande Cisco IOS à vérifier ou à corriger, puis la commande permettant de conserver la configuration après redémarrage.
