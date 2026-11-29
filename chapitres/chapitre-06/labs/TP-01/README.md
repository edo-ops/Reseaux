# TP-01 — Configuration de base et accès SSH sur un switch 2960

## Objectif
Configurer un switch Cisco 2960-24TT dans Cisco Packet Tracer : hostname, désactivation de la résolution DNS, mots de passe, compte local, serveur SSH v2, banner et adresse de management du VLAN 1. Le TP se termine par une connexion SSH depuis PC1 et par la sauvegarde de la configuration.

## Matériel Packet Tracer
- 1 switch Cisco 2960-24TT (SW1).
- 2 PC-PT (PC1 et PC2).
- 2 câbles copper straight-through reliant PC1 à Fa0/1 et PC2 à Fa0/2.
- Console de configuration Packet Tracer pour saisir les commandes Cisco IOS sur SW1.

## Étapes
### 1. Câbler la topologie

1. Déposer SW1, PC1 et PC2 dans l'espace de travail.
2. Relier PC1 au port FastEthernet0/1 et PC2 au port FastEthernet0/2 avec des câbles appropriés.
3. Attendre que les deux ports du switch passent en vert.

### 2. Configuration initiale sur la console

4. Ouvrir l'onglet CLI de SW1 et entrer en mode privilégié, puis en configuration globale :
```cisco
enable
configure terminal
hostname SW1
no ip domain-lookup
service password-encryption
enable secret Cisco123
banner motd #Acces reserve au personnel autorise#
```

5. Configurer la console et le compte local utilisé pour SSH :
```cisco
line console 0
 password Console123
 login
 logging synchronous
 exit
username admin privilege 15 secret Admin123
```

### 3. Activer le serveur SSH v2
6. Définir le domaine, générer la clé RSA et forcer la version 2 :

```cisco
ip domain-name exemple.local
crypto key generate rsa modulus 1024
ip ssh version 2
```
7. Autoriser uniquement SSH sur les lignes VTY :

```cisco
line vty 0 15
 login local
 transport input ssh
 exit
```
### 4. Configurer le VLAN 1 de management

8. Attribuer l'adresse de management et activer l'interface logique :
```cisco
interface vlan 1
 ip address 192.168.1.2 255.255.255.0
 no shutdown
 exit
ip default-gateway 192.168.1.1
end
```

9. Configurer PC1 en 192.168.1.10 avec masque 255.255.255.0 et PC2 en 192.168.1.11 avec le même masque.
### 5. Établir la connexion SSH

10. Depuis l'invite de commandes de PC1, saisir `ssh -l admin 192.168.1.2`.
11. Accepter l'échange de clé si Packet Tracer le demande, puis saisir le mot de passe `Admin123`.
12. Confirmer que l'invite `SW1#` apparaît sur PC1 : la session SSH est ouverte avec le privilège 15.
13. Depuis la console de SW1, exécuter `show ssh` et `show users` pour voir la session distante.
### 6. Vérifier et sauvegarder

14. Exécuter `show ip interface brief` : Vlan1, Fa0/1 et Fa0/2 doivent être `up/up`.
15. Exécuter `show running-config` et contrôler la présence du hostname, du banner, de `ip ssh version 2` et de `transport input ssh`.
16. Exécuter `copy running-config startup-config` pour enregistrer la configuration en NVRAM.
17. Depuis la session SSH, exécuter `show ip ssh` : la version 2.0 doit être indiquée.
## Vérifications

| Commande Cisco IOS | Élément attendu |
| --- | --- |
| `show ip interface brief` | Vlan1 192.168.1.2 `up/up`, ports Fa0/1 et Fa0/2 `up/up` |
| `show ip ssh` | SSH activé en version 2.0 |
| `show ssh` | Session SSH active depuis 192.168.1.10 |
| `show users` | Utilisateur `admin` connecté sur une ligne VTY |
| `show running-config` | Configuration complète visible en RAM |

## Résultats attendus

- Le banner s'affiche avant la demande de mot de passe à la console.
- PC1 obtient l'invite `SW1#` après authentification SSH avec le compte `admin`.
- `show ssh` et `show users` confirment la session distante.
- La configuration est conservée dans la startup-config après `copy running-config startup-config`.
⚠️ Si la connexion SSH échoue, vérifier d'abord `show ip ssh`, puis `show running-config` pour confirmer `transport input ssh` et l'existence du compte `admin`. Une interface VLAN 1 `down/down` signale généralement un câble débranché ou un port désactivé.
