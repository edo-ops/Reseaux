# Modèles de configuration, archivage et cohérence — Fonctionnement
## 1. Activer l'archive et le journal
```cisco
R1# mkdir flash:configs
R1# configure terminal
R1(config)# archive
R1(config-archive)# log config
R1(config-archive-log-cfg)# hidekeys
R1(config-archive-log-cfg)# logging enable
R1(config-archive)# path flash:configs/R1
R1(config-archive)# maximum 10
R1(config-archive)# write-memory
R1# archive config
R1# show archive
R1# show archive log config all
```
`write-memory` crée un snapshot à chaque `copy running-config startup-config`. ⚠️ Activez `hidekeys` avant `logging enable` pour ne pas journaliser de secret en clair.

## 2. Modifier puis comparer

```cisco
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# description LAN - version 2
R1(config-if)# end
R1# archive config
R1# show archive config differences flash:configs/R1-1 flash:configs/R1-2
Contextual Config Diffs:
 -description LAN - vers SW1 g0/1
 +description LAN - version 2
R1# show running-config | section interface GigabitEthernet0/0
R1# show running-config | include hostname|ip address
```
`+` indique une ligne présente dans la version de droite, `-` une ligne supprimée. ⚠️ Dans un tableau Markdown, le pipe d'un filtre s'écrit `\|`.

## 3. Restaurer une version

```cisco
R1# configure replace flash:configs/R1-1 force
Rollback Done
R1# show running-config | section interface GigabitEthernet0/0
R1# copy running-config startup-config
R1# configure terminal revert timer 5
R1# configure confirm
R1# copy flash:configs/R1-1 running-config
```
`configure replace` n'applique que les différences et supprime les lignes ajoutées après la version cible. `revert timer 5` programme un retour arrière automatique, validé par `configure confirm`. La dernière commande fusionne le fichier : ⚠️ ce n'est pas une restauration fiable.

## 4. Modèle de routeur commenté

```cisco
! MODELE ROUTEUR - version 1.3 - a adapter par site
hostname R1                    ! R + numero de site
enable secret <SECRET>         ! secret local, jamais en clair dans le modele
service password-encryption
no ip domain lookup
!
interface Loopback0            ! administration /32
 description ADMIN - ne pas supprimer
 ip address 10.255.0.1 255.255.255.255
!
interface GigabitEthernet0/0
 description LAN - vers SW1 g0/1
 ip address 10.10.1.1 255.255.255.0
 no shutdown
!
line vty 0 4
 login local
 transport input ssh
end
```
## 5. Contrôle de cohérence avant déploiement

| Étape | Commande IOS | Critère |
|---|---|---|
| Voir un bloc | `show running-config \| section router ospf` | aucune ligne inattendue |
| Voir les interfaces | `show ip interface brief` | toutes `up/up` |
| Comparer | `show archive config differences` | différences expliquées |
| Tester | `ping` puis `traceroute` | réponse de la cible |

⚠️ Ne jamais déployer un modèle dont les lignes `-` ne sont pas comprises : une suppression d'ACL ou de route est plus dangereuse qu'un ajout oublié.
