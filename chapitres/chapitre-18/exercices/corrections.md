# 18. Corrigés détaillés

## Exercice 1 — Mots de passe

`enable password` stocke le mot de passe avec un hachage faible, vulnérable aux attaques par dictionnaire. `service password-encryption` masque la chaîne dans `show running-config` mais ne renforce pas le hachage.

```cisco
R(config)# enable secret MotLongEtComplexe123!
```

⚠️ Le mot clé `secret` est à privilégier partout où IOS le propose, notamment pour `username ... secret`.

## Exercice 2 — Comptes et lignes VTY

```cisco
R(config)# username admin secret Admin123!
R(config)# line vty 0 4
R(config-line)# login local
R(config-line)# transport input ssh
R(config-line)# exec-timeout 5 0
R(config-line)# exit
```

`login local` demande à IOS de vérifier les identifiants dans la base des comptes locaux. `transport input ssh` refuse les connexions Telnet.

## Exercice 3 — Génération des clés

```cisco
R(config)# ip domain-name reseau.local
R(config)# crypto key generate rsa modulus 1024
R(config)# ip ssh version 2
```

La clé porte le nom `R3.reseau.local`. Sans paire de clés RSA, le serveur SSH ne peut pas démarrer : `show ip ssh` indique que SSH est désactivé et aucune connexion chiffrée n'est possible.

## Exercice 4 — Blocage des échecs

Après 5 échecs d'authentification dans une fenêtre de 45 secondes, IOS refuse les nouvelles tentatives pendant 180 secondes (quiet mode). La commande de consultation est `show login failures`.

## Exercice 5 — CDP et vérification

```cisco
R(config)# interface GigabitEthernet0/0
R(config-if)# no cdp enable
R(config-if)# exit
R# show ip ssh
R# show users
```

`show ip ssh` confirme la version et l'état du serveur ; `show users` liste les sessions actives, leur ligne VTY et l'adresse source. `show cdp neighbors detail` complète la vérification en montrant que le voisin ne reçoit plus d'informations depuis ce port.
