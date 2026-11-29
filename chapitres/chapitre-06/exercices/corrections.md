# Corrections détaillées — Configuration de base d'un switch

## Exercice 1 — Modes IOS

| Mode | Invite | Commande d'accès depuis `Switch>` |
| --- | --- | --- |
| EXEC privilégié | `Switch#` | `enable` |
| Configuration globale | `Switch(config)#` | `enable` puis `configure terminal` |
| Configuration d'interface | `Switch(config-if)#` | `interface vlan 1` depuis la configuration globale |
| Configuration de ligne | `Switch(config-line)#` | `line vty 0 15` depuis la configuration globale |

`exit` remonte d'un niveau, tandis que `end` revient directement en mode EXEC privilégié depuis n'importe quel mode de configuration.

## Exercice 2 — Identification et mot de passe

```cisco
enable
configure terminal
hostname SW1
no ip domain-lookup
enable secret Cisco123
banner motd #Acces autorise uniquement#
end
```

`hostname` modifie l'invite et l'identité utilisée pour générer la clé RSA. `no ip domain-lookup` évite qu'une faute de frappe déclenche une résolution DNS. `enable secret` stocke le mot de passe sous forme hachée et le banner est affiché avant l'authentification.

## Exercice 3 — Comptes et lignes

`password Console123` définit un mot de passe propre à la ligne console et sert avec la commande `login`. `username admin privilege 15 secret Admin123` crée un compte local haché avec le niveau de privilège maximal. Sous une ligne VTY, la commande `login local` demande d'utiliser ces comptes locaux plutôt qu'un mot de passe de ligne unique.

⚠️ `service password-encryption` masque les mots de passe en clair dans `show running-config`, mais ne remplace pas l'usage de `secret` pour les comptes sensibles.

## Exercice 4 — SSH v2

Les étapes manquantes sont :

```cisco
SW1(config)# crypto key generate rsa modulus 1024
SW1(config)# ip ssh version 2
SW1(config)# line vty 0 15
SW1(config-line)# login local
SW1(config-line)# transport input ssh
```

La génération de la clé RSA est indispensable : sans paire de clé, le serveur SSH reste désactivé. `ip ssh version 2` refuse la version 1 et `transport input ssh` interdit Telnet sur les lignes VTY. La vérification se fait avec `show ip ssh`.

## Exercice 5 — Management et sauvegarde

L'interface `Vlan1` est `down/down` parce qu'aucun port du VLAN 1 n'est actif : le câble reliant PC1 à FastEthernet0/1 est probablement débranché, ou le port est désactivé. Sur le switch, `show ip interface brief` confirme l'état des ports ; la commande `no shutdown` sous `interface fastEthernet 0/1` réactive un port administrativement désactivé.

La sauvegarde s'effectue avec :

```cisco
SW1# copy running-config startup-config
```

⚠️ Après cette copie, `show startup-config` doit afficher la même configuration que `show running-config`. Sans copie, un redémarrage du switch dans Packet Tracer efface tous les changements.
