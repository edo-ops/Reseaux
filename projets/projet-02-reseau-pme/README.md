# Projet 2 — Réseau PME

**Difficulté** : débutant · **Durée** : 3 h · **Environnement** : Cisco Packet Tracer 8.x

## Cahier des charges

Une PME possède deux services séparés : les utilisateurs et les serveurs. Le réseau doit isoler ces flux avec des VLAN, les transporter entre deux switches, puis assurer le routage entre eux.

- VLAN 10 `Utilisateurs` : `192.168.10.0/24`, passerelle `.1`.
- VLAN 20 `Serveurs` : `192.168.20.0/24`, passerelle `.1`.
- VLAN 99 `Management` : `192.168.99.0/24`, passerelle `.1`.
- Trunk 802.1Q entre `SW1` et `SW2`, VLAN 99 en native.
- Routage inter-VLAN par `R1` en router-on-a-stick.
- STP activé avec `portfast` et `bpduguard` sur les ports d'accès.

## Contraintes

- Deux switches 2960 minimum, un routeur 1941/2911 avec une seule interface vers `SW1`.
- Aucune adresse statique sur les PC : DHCP via le routeur.
- Le trafic entre VLAN 10 et VLAN 20 doit passer par `R1` (observable avec `traceroute`).

## Topologie

```mermaid
flowchart TB
    PC1[PC VLAN 10] --- SW1[SW1]
    PC2[PC VLAN 20] --- SW1
    SW1 ---|trunk 802.1Q| SW2[SW2]
    SW2 ---|g0/0.10 .20| R1[R1 router-on-a-stick]
    SRV[Server VLAN 20] --- SW2
```

## Tests d'acceptation

| Test | Depuis | Commande / action | Résultat attendu |
|---|---|---|---|
| VLAN créés | `SW1` | `show vlan brief` | 10, 20, 99 avec les bons ports |
| Trunk | `SW1` | `show interfaces trunk` | VLAN 10,20 autorisés, native 99 |
| Sous-interfaces | `R1` | `show ip interface brief` | `g0/0.10` et `.20` en `up/up` |
| DHCP | `PC1` | `ipconfig /all` | Adresse dans `192.168.10.0/24` |
| Inter-VLAN | `PC1` | `ping 192.168.20.x` | 0 % de perte |
| Chemin | `PC1` | `traceroute 192.168.20.x` | Passage par `192.168.10.1` |
| STP | `SW1` | `show spanning-tree` | Ports d'accès en `FWD` avec portfast |

## Grille d'évaluation (/100)

| Critère | Points |
|---|---|
| Conception VLAN et plan d'adressage | 25 |
| Configuration switches et trunk | 30 |
| Router-on-a-stick et DHCP | 25 |
| Tests et captures `show` | 10 |
| Documentation et diagnostic d'un trunk mal autorisé | 10 |

## Pistes de correction

Voir les chapitres [07](../../chapitres/chapitre-07/README.md), [08](../../chapitres/chapitre-08/README.md) et [11](../../chapitres/chapitre-11/README.md).

---

[← Projet 1 — Réseau domestique](../projet-01-reseau-domestique/README.md) · [Projet 3 — Réseau multi-bâtiments →](../projet-03-multi-batiments/README.md)
