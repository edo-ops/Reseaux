# 21. PKI, TLS et HTTPS sur équipements Cisco — fonctionnement

## 1. Génération de la paire de clés RSA

La clé porte un nom, ou *label*, qui permet de la référence dans un trustpoint ou un profil. La taille de 2048 bits est un compromis acceptable pour le TP.

```cisco
R1# clock set 10:00:00 29 November 2026
R1# configure terminal
R1(config)# hostname R1
R1(config)# ip domain-name exemple.local
R1(config)# crypto key generate rsa modulus 2048 label CLE_R1
R1# show crypto key mypubkey rsa CLE_R1
```

La sortie affiche le nom de la clé, sa taille et son empreinte. ⚠️ La commande `crypto key zeroize rsa` détruit la clé : tous les certificats et sessions qui en dépendent deviennent inutilisables.

## 2. Trustpoint et cycle d'inscription (aperçu)

Le trustpoint associe une CA, un nom de sujet et une paire de clés. L'inscription peut se faire de manière interactive avec `enrollment terminal` ; les modes automatisés reposent sur SCEP.

```cisco
R1(config)# crypto pki trustpoint TP_CA
R1(ca-trustpoint)# subject-name CN=R1.exemple.local, O=Formation
R1(ca-trustpoint)# rsakeypair CLE_R1
R1(ca-trustpoint)# enrollment terminal
R1(ca-trustpoint)# exit
R1(config)# crypto pki authenticate TP_CA
R1(config)# crypto pki enroll TP_CA
R1# show crypto pki trustpoints
R1# show crypto pki certificates
```

L'état du trustpoint passe par `enroll pending` avant l'installation du certificat. ⚠️ La prise en charge de l'inscription manuelle dépend de l'image IOS émulée : dans Packet Tracer, l'objectif est de comprendre la séquence, pas de reproduire une CA d'entreprise.

## 3. Activation du serveur HTTPS sur le routeur

Le serveur HTTPS intégré s'appuie sur la clé RSA et sur une base d'utilisateurs locale. L'accès SSH est activé en parallèle pour la gestion en ligne de commande.

```cisco
R1(config)# username admin privilege 15 secret Cisco-HTTPS-2026
R1(config)# ip http authentication local
R1(config)# ip http secure-server
R1(config)# ip http port 443
R1(config)# line vty 0 4
R1(config-line)# login local
R1(config-line)# transport input ssh
R1(config-line)# end
R1# show ip http server secure status
```

Résultat attendu : le serveur sécurisé est `enabled` sur le port `443`. ⚠️ Si aucune clé RSA n'existe, l'activation échoue : la génération de la clé doit précéder `ip http secure-server`.

## 4. Serveur Packet Tracer et client

Sur le *Server-PT*, ouvrir l'onglet *Services* puis activer le service HTTPS. Selon la version de Packet Tracer, le service FTP propose également une option FTPS : l'activer pour la démonstration et laisser le port par défaut.

```cisco
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
R1# show ip interface brief
R1# ping 192.168.10.10
```

Depuis le PC, ouvrir *Desktop*, puis *Web Browser* et saisir `https://192.168.10.1` pour le routeur et `https://192.168.10.10` pour le serveur. Le premier affiche un avertissement de certificat auto-signé qu'il faut accepter explicitement.

## 5. Vérification et diagnostic

```cisco
R1# show crypto key mypubkey rsa
R1# show ip http server secure status
R1# show crypto pki trustpoints
R1# show running-config | include http|crypto key|username
```

| Symptôme | Cause probable | Vérification |
|---|---|---|
| Page HTTPS indisponible | serveur désactivé ou clé absente | `show ip http server secure status` |
| Avertissement du navigateur | certificat auto-signé | `show crypto pki certificates` |
| Connexion refusée malgré le certificat | horloge hors validité | `show clock` |
| Authentification impossible | utilisateur local absent | `show running-config` |

⚠️ Le protocole HTTPS protège les identifiants en transit ; il ne remplace pas un mot de passe robuste ni une politique de renouvellement des certificats.
