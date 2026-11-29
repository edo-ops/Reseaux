[← 08. Routage inter-VLAN](../chapitre-08/README.md) · [Phase 2](../../phases/phase-02.md) · [Sommaire](../../README.md) · [10. EtherChannel et agrégation de liens →](../chapitre-10/README.md)

---

---

---

# 09. STP et RSTP

Ce chapitre explique comment le protocole Spanning Tree empêche les boucles de couche 2, comment est élu le root bridge et comment le protocole RSTP accélère la convergence, avec Cisco IOS et Cisco Packet Tracer.

## Objectifs pédagogiques

- Expliquer les conséquences d'une boucle de couche 2 (tempête de broadcast, instabilité de la table MAC).
- Décrire l'élection du root bridge à partir du Bridge ID et du coût de chemin.
- Identifier les rôles de port (root, designated, alternate/blocked) et les états STP/RSTP.
- Configurer `spanning-tree mode rapid-pvst`, la priorité du root, `portfast` et `bpduguard`.
- Observer une bascule de topologie après coupure d'un lien dans un triangle de commutateurs.

## Prérequis

- Chapitre 07 — VLAN et trunk 802.1Q.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

**3 h 30** : 1 h 15 de cours, 1 h 30 de TP, 45 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts](cours/concepts.md) : boucles L2, BPDU, élection, rôles et états, STP/RSTP.
- [Cours — Fonctionnement](cours/fonctionnement.md) : algorithmes, configuration IOS, portfast, bpduguard, vérifications.
- [Cours — Schémas et diagrammes](cours/schemas/diagrammes.md) : triangle redondé, élection et changement d'état.
- [TP 01 — STP/RSTP en triangle](labs/TP-01/README.md) : identification du root, bascule après coupure, vérifications.
  - [Topologie du TP](labs/TP-01/topology.md)
  - [Plan d'adressage du TP](labs/TP-01/addressing.md)
  - [Configurations IOS commentées](labs/TP-01/configurations/running-config.txt)
- [Exercices](exercices/questions.md) : 5 exercices d'application.
- [Corrigés des exercices](exercices/corrections.md) : corrigés détaillés et commandes IOS.
- [Évaluation](evaluation/evaluation.md) : 10 questions, scénario de dépannage et grille sur 20.
- [Ressources et références](ressources/references.md) : documentation Cisco, normes et chapitres voisins.

---

[← 08. Routage inter-VLAN](../chapitre-08/README.md) · [Phase 2](../../phases/phase-02.md) · [Sommaire](../../README.md) · [10. EtherChannel et agrégation de liens →](../chapitre-10/README.md)
