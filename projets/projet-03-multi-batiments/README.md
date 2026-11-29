# Projet 3 — Réseau multi-bâtiments

**Difficulté** : intermédiaire · **Durée** : 4 h · **Environnement** : Cisco Packet Tracer 8.x

## Cahier des charges

Trois bâtiments sont reliés par des liens point à point. Chaque bâtiment héberge un LAN et les routeurs doivent apprendre les routes automatiquement avec OSPF, avec une route par défaut vers un routeur « Internet » simulé.

- Liens inter-routeurs : `10.0.12.0/30`, `10.0.23.0/30` (R1—R2—R3).
- LAN : R1 `192.168.10.0/24`, R2 `192.168.20.0/24`, R3 `192.168.30.0/24`.
- OSPF process 1, area 0, router-id `1.1.1.1`, `2.2.2.2`, `3.3.3.3`.
- Route par défaut annoncée dans OSPF depuis R3 vers le routeur Internet `203.0.113.2`.
- `passive-interface` sur les interfaces LAN.

## Contraintes

- Aucune route statique entre les LAN : tout doit être appris par OSPF.
- Les liens point à point utilisent des /30.
- La convergence après coupure d'un lien doit être inférieure à quelques secondes dans Packet Tracer.

## Topologie

```mermaid
flowchart LR
    LAN1[LAN 192.168.10.0/24] --- R1
    R1 ---|10.0.12.0/30| R2
    R2 ---|10.0.23.0/30| R3
    R3 --- LAN3[LAN 192.168.30.0/24]
    R3 --- ISP[Internet simulé]
```

## Tests d'acceptation

| Test | Depuis | Commande / action | Résultat attendu |
|---|---|---|---|
| Voisinage OSPF | `R1` | `show ip ospf neighbor` | Voisin `2.2.2.2` en `FULL` |
| Routes apprises | `R1` | `show ip route ospf` | `O 192.168.20.0/24` et `.30.0/24` |
| Route par défaut | `R1` | `show ip route 0.0.0.0` | `O*E2` via `3.3.3.3` |
| Connectivité | PC LAN1 | `ping 192.168.30.x` | 0 % de perte |
| Chemin | PC LAN1 | `traceroute 192.168.30.x` | R1 → R2 → R3 |
| Convergence | `R2` | couper le lien R2—R3 puis `show ip route` | Nouveau chemin appris |

## Grille d'évaluation (/100)

| Critère | Points |
|---|---|
| Plan d'adressage /30 et LAN | 20 |
| Configuration OSPF et router-id | 30 |
| Route par défaut et passive-interface | 20 |
| Tests de convergence et `show` | 20 |
| Documentation et analyse de panne | 10 |

## Pistes de correction

Voir les chapitres [12](../../chapitres/chapitre-12/README.md), [13](../../chapitres/chapitre-13/README.md) et [14](../../chapitres/chapitre-14/README.md).

---

[← Projet 2 — Réseau PME](../projet-02-reseau-pme/README.md) · [Projet 4 — Interconnexion de sites →](../projet-04-interconnexion-sites/README.md)
