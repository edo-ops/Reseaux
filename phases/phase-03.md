# Phase 3 — Routage et interconnexion

**Niveau** : intermédiaire · **Durée estimée** : 12 à 14 h · **Environnement** : Cisco Packet Tracer 8.x

## Objectif de la phase

Faire communiquer plusieurs réseaux : lire une table de routage, écrire des routes statiques, comparer RIP/EIGRP, déployer OSPF mono-zone puis multi-zones, traduire les adresses avec NAT/PAT et filtrer le trafic avec des ACL.

## Chapitres

| N° | Chapitre | Prérequis |
|---|---|---|
| 12 | [Tables de routage et routes statiques](../chapitres/chapitre-12/README.md) | Phase 2 |
| 13 | [RIP et EIGRP](../chapitres/chapitre-13/README.md) | Chapitre 12 |
| 14 | [OSPF mono-zone](../chapitres/chapitre-14/README.md) | Chapitre 13 |
| 15 | [OSPF multi-zones et redistribution](../chapitres/chapitre-15/README.md) | Chapitre 14 |
| 16 | [NAT et PAT](../chapitres/chapitre-16/README.md) | Chapitre 14 |
| 17 | [ACL standards et étendues](../chapitres/chapitre-17/README.md) | Chapitre 12 |

## Compétences acquises

- interpréter les codes `C`, `S`, `R`, `D`, `O` d'une table de routage ;
- choisir entre next-hop et interface sortante pour une route statique ;
- expliquer la convergence de RIP et EIGRP et comparer leurs AD ;
- établir une adjacence OSPF, lire la base de données LSDB et résumer des zones ;
- configurer PAT et une publication de service, et écrire des ACL ordonnées.

## Projet de phase

**Interconnecter plusieurs agences d'une entreprise.** Trois sites, liens point à point en /30, OSPF, NAT vers Internet simulé et ACL de filtration. Cahier des charges : [projets/projet-04-interconnexion-sites/README.md](../projets/projet-04-interconnexion-sites/README.md).

## Livrables attendus

1. Schéma d'interconnexion et plan d'adressage des liens /30.
2. Configurations des routeurs commentées.
3. Sorties de `show ip route`, `show ip ospf neighbor`, `show ip protocols`.
4. Tests `traceroute` entre les LAN et vérification des traductions NAT.
5. Tableau des ACL avec le compteur de correspondances de chaque ligne.

---

[← Phase 2 — Switching et LAN](phase-02.md) · [Phase 4 — Services et sécurité →](phase-04.md)
