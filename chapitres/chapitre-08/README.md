[← 07. VLAN et trunk 802.1Q](../chapitre-07/README.md) · [Phase 2](../../phases/phase-02.md) · [Sommaire](../../README.md) · [09. STP et RSTP →](../chapitre-09/README.md)

---

---

---

# 08. Routage inter-VLAN

Ce chapitre explique comment faire communiquer des VLAN entre eux avec Cisco IOS et Cisco Packet Tracer : le modèle router-on-a-stick par sous-interfaces 802.1Q, puis la variante SVI sur un commutateur Layer 3.

## Objectifs pédagogiques

- Justifier le recours à un équipement de couche 3 pour joindre deux VLAN.
- Configurer des sous-interfaces `GigabitEthernet0/0.10` et `.20` avec `encapsulation dot1q`.
- Comprendre le rôle du VLAN natif et l'absence d'adresse IP sur l'interface physique du routeur.
- Configurer des SVI et activer `ip routing` sur un commutateur Layer 3.
- Valider le routage avec `show ip route`, `show vlans` et des pings inter-VLAN.

## Prérequis

- Chapitre 07 — VLAN et trunk 802.1Q.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

**3 h 30** : 1 h 15 de cours, 1 h 30 de TP, 45 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts](cours/concepts.md) : sous-interfaces, 802.1Q, SVI, table de routage.
- [Cours — Fonctionnement](cours/fonctionnement.md) : cheminement d'un paquet, configurations IOS, vérifications.
- [Cours — Schémas et diagrammes](cours/schemas/diagrammes.md) : topologie router-on-a-stick et flux inter-VLAN.
- [TP 01 — Routage inter-VLAN par router-on-a-stick](labs/TP-01/README.md) : étapes, commandes, vérifications et résultats attendus.
  - [Topologie du TP](labs/TP-01/topology.md)
  - [Plan d'adressage du TP](labs/TP-01/addressing.md)
  - [Configurations IOS commentées](labs/TP-01/configurations/running-config.txt)
- [Exercices](exercices/questions.md) : 5 exercices d'application.
- [Corrigés des exercices](exercices/corrections.md) : corrigés détaillés et commandes IOS.
- [Évaluation](evaluation/evaluation.md) : 10 questions, scénario de dépannage et grille sur 20.
- [Ressources et références](ressources/references.md) : documentation Cisco, RFC et chapitres voisins.

---

[← 07. VLAN et trunk 802.1Q](../chapitre-07/README.md) · [Phase 2](../../phases/phase-02.md) · [Sommaire](../../README.md) · [09. STP et RSTP →](../chapitre-09/README.md)
