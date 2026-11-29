# 18. Évaluation — sécurité de base et accès distant SSH

## Questions (10 points)

1. Quelle commande remplace avantageusement `enable password` ?
2. Que protège réellement `service password-encryption` ?
3. Quelle commande crée le compte local `admin` avec un secret ?
4. Que signifie `login block-for 120 attempts 3 within 60` ?
5. Pourquoi le nom de domaine est-il nécessaire avant la génération de clés RSA ?
6. Quelle commande limite le serveur SSH à la version 2 ?
7. Quelle commande, sous `line vty 0 4`, interdit Telnet ?
8. Quelle commande affiche la version SSH, les tentatives et le délai d'authentification ?
9. Quelle commande liste les sessions actives avec leur adresse source ?
10. Pourquoi désactiver CDP sur un port relié à un poste utilisateur ?

## Corrigé

1. `enable secret`.
2. Elle masque les mots de passe en clair dans la configuration affichée ; elle ne renforce pas le hachage.
3. `username admin secret Admin123!`.
4. Après 3 échecs en 60 secondes, les connexions sont bloquées pendant 120 secondes.
5. IOS construit le nom de la clé à partir du nom d'hôte et du domaine, par exemple `R1.reseau.local`.
6. `ip ssh version 2`.
7. `transport input ssh`.
8. `show ip ssh`.
9. `show users`.
10. CDP annonce le nom, le modèle et la version IOS : ces informations aident un utilisateur non autorisé à reconnaître l'équipement.

## Grille de notation sur 20

| Critère | Points |
|---|---|
| Questions 1 à 5 : mots de passe, comptes, blocage, clés RSA | 10 |
| Questions 6 à 10 : SSH v2, VTY, commandes `show`, CDP | 5 |
| Scénario : diagnostic des causes et commandes de vérification | 3 |
| Correction proposée complète et sûre (session console conservée) | 2 |

## Scénario de dépannage

**Situation.** Depuis `PC-ADMIN`, la commande `ssh -l admin 192.168.10.1` échoue immédiatement par `Connection refused`. Le ping vers `192.168.10.1` fonctionne. La session console reste ouverte sur R1.

**Analyse attendue.**

1. Vérifier avec `show ip ssh` si le serveur SSH est actif et en version 2. Si aucune clé RSA n'a été générée, exécuter `ip domain-name reseau.local` puis `crypto key generate rsa modulus 1024`.
2. Contrôler les lignes VTY avec `show running-config | section line vty` : présence de `login local` et de `transport input ssh`.
3. Vérifier le compte local avec `show running-config | include username` : le `username admin secret` doit exister.
4. Contrôler `show login failures` : un blocage `login block-for` peut être actif après plusieurs échecs ; attendre la fin du quiet mode.
5. Vérifier qu'une ACL n'est pas appliquée aux VTY ou à l'interface, et conserver la console ouverte pendant chaque correction.
6. Après correction, retenter SSH et confirmer avec `show users` l'ouverture de `vty 0` depuis `192.168.10.10`.
