# Fonctionnement — Configuration de base sur Cisco IOS

## 1. Parcourir les modes IOS

Depuis l'invite `Switch>`, la commande `enable` ouvre le mode privilégié, puis `configure terminal` ouvre la configuration globale. `exit` remonte d'un niveau et `end` revient directement en mode EXEC privilégié.

```cisco
Switch> enable
Switch# configure terminal
Switch(config)# hostname SW1
SW1(config)# no ip domain-lookup
SW1(config)# interface vlan 1
SW1(config-if)# ip address 192.168.1.2 255.255.255.0
SW1(config-if)# no shutdown
SW1(config-if)# end
SW1#
```

⚠️ La commande `disable` ramène l'utilisateur du mode privilégié au mode utilisateur. Le `?` et la complétion par tabulation sont disponibles à chaque invite Cisco IOS.

## 2. Sécuriser les accès locaux

```cisco
SW1(config)# enable secret Cisco123
SW1(config)# service password-encryption
SW1(config)# line console 0
SW1(config-line)# password Console123
SW1(config-line)# login
SW1(config-line)# exit
SW1(config)# username admin privilege 15 secret Admin123
```

`enable secret` protège le passage en mode privilégié, tandis que `login` sur la ligne console exige le mot de passe défini. Le compte local `admin` avec privilège 15 servira à l'authentification SSH.

⚠️ `service password-encryption` n'est pas un chiffrement fort : il masque simplement les mots de passe dans `show running-config`. Les mots de passe définis avec `secret` restent hachés.

## 3. Mettre en place SSH v2

```cisco
SW1(config)# ip domain-name exemple.local
SW1(config)# crypto key generate rsa modulus 1024
SW1(config)# ip ssh version 2
SW1(config)# line vty 0 15
SW1(config-line)# login local
SW1(config-line)# transport input ssh
SW1(config-line)# exit
```

La clé RSA est générée à partir du hostname et du domaine : changer l'un ou l'autre après la génération rend la clé obsolète. `transport input ssh` refuse tout accès Telnet sur les lignes VTY.

```cisco
SW1# show ip ssh
SSH Enabled - version 2.0
Authentication timeout: 120 secs; Authentication retries: 3
SW1# show ssh
```

## 4. Vérifier et sauvegarder

```cisco
SW1# show ip interface brief
Vlan1                 192.168.1.2     YES manual up         up
FastEthernet0/1       unassigned      YES unset  up         up
FastEthernet0/2       unassigned      YES unset  up         up
SW1# show running-config
SW1# show users
SW1# copy running-config startup-config
[OK]
```

`show running-config` affiche la configuration active en RAM ; `show users` liste les sessions connectées, y compris la session SSH ouverte depuis un PC. `copy running-config startup-config` enregistre la configuration en NVRAM.

⚠️ Après une connexion SSH réussie, `show ssh` affiche la version et l'état de la session. Si aucune session n'apparaît alors que le PC affiche une connexion, vérifier les lignes VTY et le compte local.
## 5. Connectivité de management

```cisco
SW1# ping 192.168.1.10
!!!!!
```
Le ping valide la couche IP entre le PC et l'interface VLAN 1. Il ne valide pas SSH : il faut ensuite ouvrir la session depuis l'invite du PC Packet Tracer puis contrôler `show ssh` sur le switch.
