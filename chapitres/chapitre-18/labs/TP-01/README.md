# TP 01 — Sécurisation de R1 et connexion SSH depuis la PC

## Objectif

Durcir le routeur Cisco 2911 `R1` (mot de passe privilégié, chiffrement des mots de passe, comptes locaux, blocage des échecs), activer SSH version 2 sur les lignes VTY, désactiver CDP sur le port face à la PC, puis se connecter à R1 depuis la PC Packet Tracer et vérifier l'état du service.

## Matériel Packet Tracer

- 1 routeur Cisco 2911 nommé `R1`, interface `GigabitEthernet0/0`.
- 1 PC Packet Tracer nommée `PC-ADMIN` avec client SSH intégré à l'invite de commande.
- 1 switch 2960 (facultatif) pour relier la PC à R1.
- 1 câble cuivre droit et 1 câble console pour conserver un accès local.

## Étapes

### 1. Câblage et connectivité

1. Relier `PC-ADMIN` à `Gi0/0` de R1, directement ou via le switch.
2. Appliquer l'adressage du [plan d'adressage](addressing.md) : R1 en `192.168.10.1/24`, PC en `192.168.10.10/24` avec passerelle `192.168.10.1`.
3. Vérifier le ping depuis l'invite de la PC : `ping 192.168.10.1`.

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
```

### 2. Mots de passe et compte local

```cisco
R1(config)# enable secret Cisco123!
R1(config)# service password-encryption
R1(config)# username admin secret Admin123!
R1(config)# login block-for 120 attempts 3 within 60
```

⚠️ Ne jamais utiliser `enable password` : `enable secret` applique un hachage beaucoup plus résistant.

### 3. Clés RSA et SSH version 2

```cisco
R1(config)# ip domain-name reseau.local
R1(config)# crypto key generate rsa modulus 1024
R1(config)# ip ssh version 2
R1(config)# ip ssh authentication-retries 3
R1(config)# ip ssh time-out 60
```

### 4. Lignes VTY et console

```cisco
R1(config)# line vty 0 4
R1(config-line)# login local
R1(config-line)# transport input ssh
R1(config-line)# exec-timeout 5 0
R1(config-line)# exit
R1(config)# line con 0
R1(config-line)# password Console123!
R1(config-line)# login local
R1(config-line)# exit
```

⚠️ Garder une session console ouverte pendant toute la manipulation : une erreur sur `transport input ssh` ou sur une ACL VTY peut couper l'accès distant.

### 5. Désactiver CDP sur le port exposé

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# no cdp enable
R1(config-if)# exit
```

### 6. Test depuis la PC Packet Tracer

1. Dans l'invite de commande de `PC-ADMIN`, saisir `ssh -l admin 192.168.10.1`.
2. Fournir le mot de passe `Admin123!` lors de l'invite.
3. Saisir `enable`, puis le mot de passe `Cisco123!` pour obtenir `R1#`.
4. Tenter ensuite `telnet 192.168.10.1` : la connexion doit être refusée.
5. Provoquer trois authentifications erronées pour observer le blocage temporaire, puis attendre la fin de la période de quiet mode.

### 7. Vérifications Cisco IOS

```cisco
R1# show ip ssh
R1# show users
R1# show login failures
R1# show cdp neighbors detail
R1# show running-config | include enable secret|username|ip ssh|transport input
```

## Résultats attendus

- `show ip ssh` indique `SSH Enabled - version 2.0` avec 3 tentatives et un délai de 60 secondes.
- `show users` liste la session SSH active et l'adresse source de la PC.
- Telnet depuis la PC est refusé.
- `show running-config` ne montre aucun mot de passe en clair sur les lignes VTY après `service password-encryption`.
- Aucune annonce CDP n'est reçue sur le port relié à la PC.
- Après trois échecs, `login block-for` refuse temporairement les nouvelles connexions.
