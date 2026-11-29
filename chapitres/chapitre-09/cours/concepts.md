# STP et RSTP — concepts

## 1. Le problème de la boucle de couche 2

Une topologie redondée améliore la disponibilité, mais elle crée une boucle si aucun protocole ne bloque un chemin. Trois commutateurs reliés en triangle forment un cycle : une broadcast reçue sur un lien est relayée sur les autres, puis revient par le troisième lien.

| Conséquence | Mécanisme |
|---|---|
| Tempête de broadcast | Une trame de diffusion tourne indéfiniment et sature les liens |
| Instabilité de la table MAC | La même adresse MAC est apprise successivement sur deux ports |
| Duplication des trames | Le destinataire reçoit plusieurs copies de la même trame |

⚠️ Le TTL d'un paquet IP n'arrête **pas** une trame Ethernet de couche 2 : seul STP/RSTP peut supprimer la boucle.

## 2. Spanning Tree Protocol (802.1D)

STP élit un **root bridge** et désactive logiquement les chemins redondants. Les commutateurs échangent des **BPDU** (Bridge Protocol Data Unit) pour construire un arbre sans cycle.

| Élément | Définition |
|---|---|
| Bridge ID | Priorité (16 bits) + identifiant étendu (VID) + adresse MAC du commutateur |
| Priorité par défaut | 32768, modifiable par pas de 4096 |
| Root bridge | Commutateur avec le **Bridge ID le plus faible** |
| Coût de chemin | Somme des coûts des liens vers la racine (plus le débit est élevé, plus le coût est faible) |

Si deux commutateurs ont la même priorité, l'adresse MAC la plus faible départage : l'élection n'est donc pas prévisible sans configuration explicite.

## 3. Rôles et états des ports

| Rôle | Fonction |
|---|---|
| Root port | Seul port d'un commutateur non-root qui mène vers la racine |
| Designated port | Port qui relaie le trafic vers un segment pour le coût le plus faible |
| Blocked / Alternate | Port redondant, trames utilisateur bloquées |
| Backup | Port redondant vers le même segment (RSTP) |

| État 802.1D | Comportement |
|---|---|
| Disabled | Port éteint administrativement |
| Blocking | Écoute des BPDU, aucun apprentissage MAC, aucun transfert |
| Listening | Participation à l'élection, aucun apprentissage MAC |
| Learning | Apprentissage MAC, aucun transfert utilisateur |
| Forwarding | Transfert normal des trames |

Les temporiseurs 802.1D sont : `Hello = 2 s`, `Max Age = 20 s`, `Forward Delay = 15 s` (deux fois, pour listening et learning).

## 4. RSTP (802.1w)

RSTP conserve le principe de l'arbre mais accélère la convergence : quelques secondes, contre 30 à 50 s en 802.1D.

| Caractéristique | STP 802.1D | RSTP 802.1w |
|---|---|---|
| Convergence | 30 à 50 s | Quelques secondes |
| Ports redondants | Blocking | Alternate ou Backup |
| Port connecté à un hôte | Passage par listening/learning | Edge port, forwarding immédiat |
| Négociation | Passive | Proposition et accord actifs |

Les états RSTP sont réduits à **Discarding**, **Learning** et **Forwarding**. Un port edge (configuré avec `spanning-tree portfast`) n'attend pas la temporisation.

## 5. Variantes Cisco et sécurité

| Mode IOS | Comportement |
|---|---|
| `pvst` | Un arbre STP par VLAN |
| `rapid-pvst` | Un arbre RSTP par VLAN, recommandé |
| `mst` | Plusieurs VLAN regroupés dans une même instance |

`portfast` autorise le forwarding immédiat sur un port d'accès connecté à un poste final. `bpduguard` désactive le port s'il reçoit un BPDU : cela empêche qu'un switch non autorisé devienne racine.

⚠️ N'activez **jamais** `portfast` sur un port reliant un autre commutateur : vous créeriez une boucle instantanée. Après violation BPDU Guard, le port passe en `err-disabled` ; `shutdown` puis `no shutdown` le réactive.

## 6. Points clés à retenir

- STP supprime les boucles L2 en bloquant logiquement un chemin redondant.
- Le root bridge est élu par le Bridge ID le plus faible ; fixez sa priorité explicitement.
- Chaque commutateur non-root a un seul root port, élu par le coût le plus faible.
- RSTP remplace `blocking` par `discarding` et converge beaucoup plus vite.
- `portfast` + `bpduguard` sécurisent les ports d'accès, jamais les trunks.
