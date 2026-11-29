# Administration IOS avancée — Concepts

## 1. Les modes d'exécution d'IOS

Cisco IOS organise l'accès à l'équipement en modes imbriqués. Chaque mode expose un sous-ensemble de commandes et se reconnaît à son invite.

| Mode | Invite | Commande d'entrée | Commande de sortie |
|---|---|---|---|
| EXEC utilisateur | `Routeur>` | connexion console ou VTY | `exit` |
| EXEC privilégié | `Routeur#` | `enable` | `disable` |
| Configuration globale | `Routeur(config)#` | `configure terminal` | `end` ou `exit` |
| Configuration d'interface | `Routeur(config-if)#` | `interface g0/0` | `exit` |
| Configuration de ligne | `Routeur(config-line)#` | `line vty 0 4` | `exit` |
| Configuration de routeur | `Routeur(config-router)#` | `router ospf 1` | `exit` |
| ROMmon | `rommon>` | interruption du démarrage | `continue` |

⚠️ Une commande de vérification `show` s'exécute en EXEC privilégié pour les sorties complètes. En mode utilisateur, certaines sorties sont tronquées ou refusées.

⚠️ `exit` depuis la configuration globale ramène en EXEC privilégié ; `end` y ramène directement depuis n'importe quel sous-mode.

## 2. L'aide intégrée comme outil de découverte

Le point d'interrogation `?` affiche la liste des commandes disponibles dans le mode courant. `sh?` propose toutes les commandes commençant par `sh`. La tabulation complète un mot unique.

Les filtres de sortie réduisent les longues configurations :

| Filtre | Rôle | Exemple |
|---|---|---|
| `\| include` | affiche les lignes contenant le motif | `show running-config \| include hostname` |
| `\| exclude` | cache les lignes contenant le motif | `show ip route \| exclude connected` |
| `\| section` | affiche un bloc et ses sous-lignes | `show running-config \| section interface` |
| `\| begin` | commence l'affichage au motif | `show version \| begin IOS Software` |
| `\| redirect` | enregistre la sortie | `show tech-support \| redirect flash:tech.txt` |

⚠️ Le caractère `|` fait partie de la commande IOS ; dans un document Markdown, il doit être échappé `\|` pour ne pas casser un tableau.

## 3. Inventaire et état système

- `show version` donne la version IOS, l'uptime, la cause du dernier rechargement, la mémoire et le nombre d'interfaces.
- `show inventory` liste les châssis, modules, ports et numéros de série (PID, SN) : c'est la base d'un inventaire d'exploitation.
- `show processes cpu` mesure l'occupation processeur sur 5 secondes, 1 minute et 5 minutes, ainsi que la répartition par processus.
- `show memory statistics` affiche la mémoire libre, utilisée et la plus grande zone contiguë disponible.
- `show logging` et `show clock` contextualisent les événements.

| Commande | Information clé | Seuil d'alerte indicatif |
|---|---|---|
| `show version` | uptime, cause du reload | rechargement répété |
| `show inventory` | PID, SN, emplacements | module `unknown` |
| `show processes cpu` | CPU 5 s / 1 min / 5 min | > 70 % soutenu |
| `show memory statistics` | free, largest free block | bloc contigu très faible |

## 4. Découverte du voisinage : CDP et LLDP

CDP (Cisco Discovery Protocol) est propriétaire et actif par défaut sur la plupart des équipements Cisco. LLDP (IEEE 802.1AB) est standard et interopérable avec d'autres constructeurs. Les deux sont des protocoles de couche 2 : ils n'exigent pas d'IP et fonctionnent sur des liens directs entre équipements.

`show cdp neighbors` affiche l'identifiant du voisin, son port local, son type, son port distant et sa capacité (R pour routeur, S pour switch). `show cdp neighbors detail` ajoute l'adresse de gestion et la version IOS. `show lldp neighbors` fournit les équivalents LLDP.

⚠️ CDP et LLDP annoncent des informations sensibles (version IOS, adresses) : les désactiver sur les ports utilisateurs avec `no cdp enable` et `no lldp transmit` est une bonne pratique.

## 5. Sauvegarde, rechargement et diagnostic global

La configuration active réside en RAM (`running-config`) ; la configuration de démarrage réside en NVRAM (`startup-config`). `copy running-config startup-config` rend les changements persistants. `reload` redémarre l'équipement ; `reload in 5` programme un rechargement de sécurité, annulable par `reload cancel`.

`show tech-support` concatène de nombreuses sorties `show` : version, configuration, interfaces, CPU, mémoire, CDP, erreurs. C'est le jeu de données standard à joindre à un ticket Cisco.

⚠️ Ne jamais lancer `reload` sans avoir sauvegardé et sans fenêtre de maintenance. ⚠️ `write erase` supprime la configuration de démarrage : avant un TP, vérifier quel fichier est effacé.
