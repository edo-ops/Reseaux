# 18. Fonctionnement — durcissement et configuration SSH

## 18.1 Durcir les mots de passe

La première étape protège le mode privilégié et les mots de passe en clair de la configuration.

```cisco
R1(config)# enable secret Cisco123!
R1(config)# service password-encryption
R1(config)# username admin secret Admin123!
R1(config)# login block-for 120 attempts 3 within 60
```

⚠️ Le mot clé `secret` hache le mot de passe, contrairement à `password`. Toujours préférer `enable secret` à `enable password`.

## 18.2 Générer la paire de clés RSA

SSH a besoin d'un nom de domaine et d'une paire de clés RSA. Une clé de 1024 bits suffit pour Packet Tracer.

```cisco
R1(config)# ip domain-name reseau.local
R1(config)# crypto key generate rsa modulus 1024
The name for the keys will be: R1.reseau.local
R1(config)# ip ssh version 2
R1(config)# ip ssh authentication-retries 3
R1(config)# ip ssh time-out 60
```

⚠️ `ip ssh version 2` doit être saisi après la génération des clés. Sans clé RSA, le serveur SSH ne démarre pas et `show ip ssh` affiche un état désactivé.

## 18.3 Configurer les lignes VTY

```cisco
R1(config)# line vty 0 4
R1(config-line)# login local
R1(config-line)# transport input ssh
R1(config-line)# exec-timeout 5 0
R1(config-line)# exit
```

Le mot clé `transport input ssh` interdit Telnet : une tentative `telnet 192.168.10.1` depuis la PC échoue immédiatement.

## 18.4 Limiter CDP sur un port exposé

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# description PORT_FACE_A_LA_PC
R1(config-if)# no cdp enable
R1(config-if)# exit
R1# show cdp neighbors detail
```

Si le port est relié à un autre équipement Cisco de confiance, CDP peut rester actif. Sur un port où un utilisateur final peut brancher un poste, la désactivation est recommandée.

## 18.5 Vérification du service

```cisco
R1# show ip ssh
SSH Enabled - version 2.0
Authentication timeout: 60 secs; Authentication retries: 3
R1# show users
R1# show login failures
R1# show running-config | include username|transport input|ip ssh
```

## 18.6 Connexion depuis la PC Packet Tracer

Dans l'invite de commande de la PC Packet Tracer, saisir :

```cisco
PC> ssh -l admin 192.168.10.1
Password: Admin123!
R1> enable
Password: Cisco123!
R1#
```

⚠️ Si une ACL doit être appliquée aux lignes VTY, garder la session console ouverte jusqu'à la validation complète : un ordre de lignes incorrect pourrait bloquer l'accès à distance.

L'ordre recommandé est : adresser l'interface, vérifier le ping, créer les secrets et le compte, configurer `login block-for`, générer RSA puis activer SSH v2, passer `login local` et `transport input ssh`, désactiver CDP, enfin tester SSH et vérifier `show ip ssh` et `show users`.
