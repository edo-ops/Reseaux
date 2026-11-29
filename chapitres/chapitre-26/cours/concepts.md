# Modèles de configuration, archivage et cohérence — Concepts

## 1. Pourquoi industrialiser la configuration IOS ?

Une configuration manuelle recopiée d'un équipement à l'autre introduit trois risques : oubli d'une ligne, divergence entre sites, impossibilité de savoir qui a modifié quoi. Sans modèle écrit, deux routeurs censés être identiques divergent en quelques semaines.

Les trois piliers de la cohérence sont : le **modèle** (configuration de référence commentée), l'**archive** (historique des versions) et le **contrôle** (comparaison avant et après déploiement).

⚠️ « Automatiser » dans ce cours signifie utiliser les mécanismes intégrés à Cisco IOS et des modèles documentaires. Aucun outil externe n'est nécessaire ni autorisé dans ce cours.

## 2. La fonction `archive` d'IOS

`archive` est un mode de configuration globale. Il définit où sont stockés les snapshots et quand ils sont créés.

| Paramètre | Rôle | Exemple |
|---|---|---|
| `path` | préfixe du fichier de destination | `path flash:configs/R1` |
| `maximum` | nombre maximum de versions conservées | `maximum 10` |
| `time-period` | snapshot périodique, en minutes | `time-period 1440` |
| `write-memory` | snapshot à chaque sauvegarde | `write-memory` |
| `log config` | journal des commandes de configuration | `logging enable` |

Les fichiers créés portent le préfixe suivi d'un numéro incrémenté : `R1-1`, `R1-2`, etc. `show archive` liste les versions disponibles et indique la plus récente.

⚠️ `maximum` ne peut pas être utilisé avec une destination réseau (TFTP, FTP) : il n'est applicable qu'à un système de fichiers local tel que `flash:`.

## 3. Journal des modifications : `log config`

Le sous-mode `log config` active l'enregistrement des commandes de configuration exécutées. Chaque entrée contient un index, un numéro de session, l'utilisateur, la ligne d'accès et la commande.

`logging enable` active le journal, `logging size` fixe le nombre d'entrées conservées, `notify syslog` envoie les changements vers la syslog et `hidekeys` masque les mots de passe saisis en clair.

⚠️ Activez `hidekeys` avant `logging enable` si des secrets peuvent être saisis : sans cela, une commande `enable secret ...` apparaît en clair dans le journal.

## 4. Comparer et restaurer

`show archive config differences` compare deux fichiers ou une archive et la configuration courante. Les lignes préfixées par `+` sont ajoutées, celles préfixées par `-` sont supprimées. `show archive config incremental-differences` liste uniquement les lignes qui seraient ajoutées à `running-config`.

La **restauration** (restore) consiste à revenir à une version antérieure. Cisco IOS la réalise avec `configure replace <url>`, qui applique uniquement les différences et supprime les lignes disparues. `copy flash:fichier running-config` n'est pas une restauration : c'est une **fusion** qui conserve les lignes absentes du fichier source.

| Opération | Commande | Comportement |
|---|---|---|
| Snapshot manuel | `archive config` | copie `running-config` vers l'archive |
| Comparaison | `show archive config differences f1 f2` | affiche `+` et `-` |
| Restauration | `configure replace flash:R1-1` | remplace intégralement `running-config` |
| Fusion | `copy flash:R1-1 running-config` | ajoute sans supprimer |

## 5. Modèles et conventions de nommage

Un modèle est un fichier texte IOS commenté avec `!` qui sert de référence. Il contient les sections standardisées : hostname, secrets, interfaces, protocoles de routage, ACL, lignes VTY, SNMP et bannière. Les valeurs propres à un site sont repérées par des commentaires explicites.

| Élément | Convention | Exemple |
|---|---|---|
| Routeur de site | `R` + identifiant | `R12` |
| Switch d'accès | `SW-A` + étage | `SW-A3` |
| Loopback d'admin | `Loopback0`, /32 | `10.255.0.12/32` |
| Description d'interface | `Rôle - vers équipement port` | `LAN - vers SW-A3 g0/1` |
| Fichier d'archive | `NOMCONFIG-version` | `R12-4` |

## 6. Contrôle de cohérence avant déploiement

Avant d'appliquer un modèle, on vérifie l'existant avec `show running-config | section <bloc>`, `show running-config | include <motif>` et `show ip interface brief`. Après déploiement, on compare avec l'archive et on valide la connectivité.

⚠️ Une configuration « conforme » n'est pas forcément « fonctionnelle » : la cohérence textuelle ne dispense jamais des tests `ping` et `traceroute`.
