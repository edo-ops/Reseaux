# Évaluation — Configuration de base d'un switch Cisco IOS

## Consignes

Répondez aux dix questions suivantes (1,5 point chacune), puis traitez le scénario de dépannage (5 points). Total : 20 points. Citez la commande Cisco IOS exacte lorsque la question le demande.

## Questions

1. Quelle commande ouvre le mode EXEC privilégié depuis l'invite `Switch>` ?
2. Quelle invite affiche le mode configuration globale ?
3. À quoi sert `no ip domain-lookup` ?
4. Quelle commande protège le passage en mode privilégié avec un mot de passe haché ?
5. Pourquoi faut-il définir un hostname et un domaine avant de générer la clé RSA ?
6. Quelle commande force l'utilisation de SSH version 2 ?
7. Quelle commande autorise uniquement SSH sur les lignes VTY ?
8. Quelle commande attribue 192.168.1.2/24 à l'interface de management du switch ?
9. Quelle commande affiche la configuration active en RAM ?
10. Quelle commande sauvegarde la configuration pour qu'elle survive au redémarrage ?

## Scénario de dépannage

Un administrateur configure un switch 2960 dans Packet Tracer. Depuis PC1 (192.168.1.10/24), la commande `ssh -l admin 192.168.1.2` affiche un échec de connexion. Sur le switch, `show ip ssh` indique que SSH est activé en version 2.0 et `show ip interface brief` affiche `Vlan1 up/up`. Décrivez les vérifications à mener et les corrections possibles, dans un ordre logique.

## Corrigé des questions

1. `enable`.
2. `Switch(config)#`.
3. Elle empêche Cisco IOS d'interpréter une commande mal saisie comme un nom DNS à résoudre, ce qui évite une attente inutile.
4. `enable secret`.
5. La clé RSA est dérivée du couple hostname et domaine : ils doivent être définis avant la génération, sinon la clé doit être régénérée.
6. `ip ssh version 2`.
7. `transport input ssh` sous `line vty 0 15` (ou la plage de lignes concernée).
8. `interface vlan 1` puis `ip address 192.168.1.2 255.255.255.0` et `no shutdown`.
9. `show running-config`.
10. `copy running-config startup-config`.

## Corrigé du scénario

1. SSH est actif et l'interface VLAN 1 est `up/up` : le problème ne vient ni du serveur SSH ni de l'interface logique.
2. Vérifier l'adresse IP du PC avec sa fenêtre de configuration Packet Tracer : elle doit être 192.168.1.10/24, dans le même sous-réseau que 192.168.1.2.
3. Depuis le switch, lancer `ping 192.168.1.10`. Un échec indique un câble débranché, un port `down/down` ou un masque incorrect ; `show ip interface brief` permet de contrôler l'état de FastEthernet0/1.
4. Vérifier les lignes VTY avec `show running-config` : la ligne doit contenir `login local` et `transport input ssh`. Si `transport input telnet` est configuré, le refus SSH est attendu ; corriger avec `transport input ssh`.
5. Vérifier le compte avec `show running-config` : `username admin privilege 15 secret ...` doit exister. Si le mot de passe saisi sur PC1 est incorrect, l'authentification échoue malgré une connexion TCP réussie ; `show users` et `show ssh` permettent de confirmer l'état de la session.

## Grille de notation sur 20 points

| Élément évalué | Points |
| --- | --- |
| Questions 1 à 5 | 7,5 |
| Questions 6 à 10 | 7,5 |
| Scénario : exclusion pertinente de SSH et du VLAN 1 | 2 |
| Scénario : vérifications IP et ligne VTY | 2 |
| Scénario : contrôle du compte et conclusion | 1 |

⚠️ Une réponse qui propose de régénérer la clé RSA alors que `show ip ssh` indique une version 2.0 active est pénalisée : la clé est déjà valide.
