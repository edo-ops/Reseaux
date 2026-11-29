# Concepts — Configuration de base d'un switch Cisco IOS

## 1. Les modes de la ligne de commande Cisco IOS

L'interface en ligne de commande d'un switch Cisco IOS est organisée en modes hiérarchiques. Chaque mode accepte un ensemble limité de commandes, matérialisé par l'invite affichée à l'écran.

| Mode | Invite | Accès | Commandes typiques |
| --- | --- | --- | --- |
| EXEC utilisateur | `Switch>` | Connexion initiale | `show`, `ping`, `enable` |
| EXEC privilégié | `Switch#` | `enable` | `show running-config`, `copy` |
| Configuration globale | `Switch(config)#` | `configure terminal` | Paramètres généraux |
| Configuration d'interface | `Switch(config-if)#` | `interface ...` | Adresse, `no shutdown` |
| Configuration de ligne | `Switch(config-line)#` | `line vty 0 15` | Mot de passe, transport |

⚠️ Une commande de configuration saisie dans le mauvais mode est refusée par Cisco IOS. Le symbole `?` affiche la liste des commandes disponibles dans le mode courant.

## 2. Identification et commodités

`hostname` remplace le nom par défaut `Switch` dans l'invite et dans les messages du système. `no ip domain-lookup` empêche le switch d'interpréter une faute de frappe comme un nom à résoudre, ce qui évite une attente inutile. `banner motd` affiche un avertissement avant l'authentification.

## 3. Protection des accès

| Commande | Portée | Effet |
| --- | --- | --- |
| `enable secret` | Mode EXEC privilégié | Mot de passe haché pour `enable` |
| `password` sous `line console 0` | Console | Mot de passe de connexion locale |
| `username ... secret` | Comptes locaux | Identifiant et mot de passe hachés |
| `login local` | Ligne VTY ou console | Authentification par comptes locaux |
| `service password-encryption` | Configuration globale | Obfusque les mots de passe en clair |

⚠️ `enable secret` est préférable à `enable password` car il utilise un hachage plus robuste. Les deux ne doivent pas être définis avec la même valeur.

## 4. SSH v2 sur Cisco IOS

SSH v2 chiffre les sessions CLI à distance et remplace l'accès Telnet en clair. La mise en œuvre demande : un hostname, un domaine, une paire de clés RSA, un utilisateur local et l'autorisation de SSH sur les lignes VTY.

| Étape | Commande Cisco IOS |
| --- | --- |
| Définir le domaine | `ip domain-name exemple.local` |
| Générer la clé | `crypto key generate rsa modulus 1024` |
| Forcer la version | `ip ssh version 2` |
| Autoriser l'accès | `line vty 0 15` puis `transport input ssh` |

⚠️ Un serveur SSH n'est actif que si une paire de clés RSA existe et si au moins une ligne VTY accepte `ssh`. La commande `show ip ssh` indique l'état réel du serveur.

## 5. Interface de management VLAN 1

Le VLAN 1 existe par défaut sur un switch Cisco IOS. L'interface logique `interface vlan 1` reçoit une adresse IP de management : elle permet la connexion SSH au switch, mais elle ne transporte pas le trafic des ports utilisateurs.

| Élément | Valeur typique du TP |
| --- | --- |
| Adresse de management | 192.168.1.2 /24 |
| Passerelle par défaut | `ip default-gateway 192.168.1.1` |
| Ports actifs | FastEthernet0/1 et FastEthernet0/2 |

⚠️ Une interface VLAN 1 reste `down/down` si aucun port du VLAN n'est actif : câbler au moins un port avant de tester SSH.

## 6. Fichiers de configuration

La configuration en cours réside dans la RAM et s'affiche avec `show running-config`. La configuration de démarrage est conservée en NVRAM. La commande `copy running-config startup-config` copie la première dans la seconde pour conserver les changements après redémarrage.

⚠️ Sans `copy running-config startup-config`, toute la configuration réalisée dans Packet Tracer est perdue au redémarrage du switch.
