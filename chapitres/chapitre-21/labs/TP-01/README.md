# TP-01 — HTTPS sur routeur et serveur Packet Tracer

## Objectif

Générer une clé RSA sur R1, activer son serveur HTTPS, activer les services HTTPS et FTPS d'un serveur Packet Tracer, puis vérifier depuis un poste que les deux services sont accessibles et que les certificats utilisés sont correctement observés.

## Matériel Cisco Packet Tracer

- Routeur R1 (2911), commutateur S1 (2960), PC-PT et Server-PT.
- Quatre câbles cuivre droit et Cisco Packet Tracer 8 ou supérieur.
- La topologie est détaillée dans [topology.md](topology.md) et l'adressage dans [addressing.md](addressing.md).

⚠️ Le TP reste entièrement dans Packet Tracer : la clé et le serveur HTTPS sont configurés en CLI Cisco IOS, les services du serveur via son interface graphique.

## Étapes guidées

**1. Câblage et adressage.** Relier `R1 Gi0/1` à `S1 Fa0/1`, `S1 Fa0/2` au PC et `S1 Fa0/3` au serveur. Dans *IP Configuration* du PC, saisir `192.168.10.10`, masque `255.255.255.0`, passerelle `192.168.10.1`. Sur le serveur, saisir `192.168.10.20` avec le même masque et la même passerelle.
```cisco
R1> enable
R1# configure terminal
R1(config)# hostname R1
R1(config)# ip domain-name exemple.local
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
R1# ping 192.168.10.20
```

Résultat attendu : `show ip interface brief` affiche `Gi0/1` en `up/up` et le ping vers le serveur réussit.

**2. Services du serveur Packet Tracer.** Sur le Server-PT, ouvrir *Desktop*, puis *Services* : dans la section HTTP, activer HTTP et HTTPS et laisser le port `443`. Dans la section FTP, activer le service et l'option FTPS si elle est proposée par la version de Packet Tracer. Vérifier que les utilisateurs du serveur disposent d'un mot de passe.

**3. Horloge et clé RSA sur R1.** La date du certificat dépend de l'horloge locale du routeur.
```cisco
R1# clock set 10:00:00 29 November 2026
R1# show clock
R1# configure terminal
R1(config)# crypto key generate rsa modulus 2048 label CLE_R1
R1# show crypto key mypubkey rsa CLE_R1
```

Résultat attendu : la clé `CLE_R1` apparaît avec une taille de 2048 bits et une empreinte. ⚠️ Une clé déjà existante porte le même nom : utiliser un autre label ou la supprimer avec `crypto key zeroize rsa` uniquement si aucune session n'en dépend.

**4. Trustpoint en observation.** Créer le trustpoint de démonstration et observer son état avant toute signature de certificat.
```cisco
R1(config)# crypto pki trustpoint TP_CA
R1(ca-trustpoint)# subject-name CN=R1.exemple.local, O=Formation
R1(ca-trustpoint)# rsakeypair CLE_R1
R1(ca-trustpoint)# enrollment terminal
R1(ca-trustpoint)# end
R1# show crypto pki trustpoints
```

Résultat attendu : le trustpoint `TP_CA` est présent avec un état d'inscription en attente. ⚠️ `crypto pki authenticate` et `crypto pki enroll` nécessitent une CA : la démonstration s'arrête à la préparation du trustpoint dans Packet Tracer.

**5. Activation du serveur HTTPS sur R1.**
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

Résultat attendu : le serveur sécurisé est actif sur le port `443`. Si la commande est refusée, générer la clé RSA avant de réessayer.

**6. Test depuis le poste client.** Depuis le PC, ouvrir *Desktop* puis *Web Browser* et saisir `https://192.168.10.1`. Accepter l'avertissement de certificat auto-signé, puis s'authentifier avec `admin` et `Cisco-HTTPS-2026`. Répéter l'opération vers `https://192.168.10.20` pour joindre le serveur Packet Tracer.

Résultat attendu : les deux pages s'affichent ; l'avertissement du navigateur est normal pour R1 car son certificat est auto-signé. Sur le serveur, la page par défaut du service HTTP confirme que TLS est actif.

**7. Vérifications finales.**
```cisco
R1# show crypto key mypubkey rsa
R1# show ip http server secure status
R1# show crypto pki trustpoints
R1# show running-config
R1# copy running-config startup-config
```

Résultat attendu : la configuration contient `crypto key generate rsa label CLE_R1`, `ip http secure-server` et l'utilisateur local. Le serveur Packet Tracer conserve ses services activés après sauvegarde du projet.

## Critères de réussite

- La clé RSA `CLE_R1` existe et est visible dans `show crypto key mypubkey rsa`.
- Le serveur HTTPS du routeur est actif et accessible depuis le PC.
- Les services HTTPS et FTPS sont activés sur le serveur Packet Tracer.
