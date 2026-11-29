[← 06. Configuration de base d'un switch Cisco IOS](../chapitre-06/README.md) · [Phase 2](../../phases/phase-02.md) · [Sommaire](../../README.md) · [08. Routage inter-VLAN →](../chapitre-08/README.md)

---

---

---

# 07. VLAN et trunk 802.1Q

Ce chapitre pose les bases de la segmentation de couche 2 avec Cisco IOS et Cisco Packet Tracer : séparer les domaines de diffusion avec des VLAN, puis transporter plusieurs VLAN sur un seul lien grâce au trunk 802.1Q.

## Objectifs pédagogiques

- Expliquer la différence entre domaine de collision et domaine de diffusion.
- Décrire le format d'une trame taguée 802.1Q (TPID, PCP, DEI, VID) et le rôle du VLAN natif.
- Configurer des ports d'accès et un trunk entre deux commutateurs Cisco.
- Vérifier et interpréter `show vlan brief`, `show interfaces trunk` et `show mac address-table`.
- Distinguer les pings intra-VLAN (permis) des pings inter-VLAN (bloqués sans routage).

## Prérequis

- Chapitre 06 — Configuration de base d'un switch Cisco IOS.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

**3 heures** : 1 h de cours et démonstrations, 1 h 30 de TP, 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts](cours/concepts.md) : domaines de diffusion, VLAN, tag 802.1Q, ports access et trunk.
- [Cours — Fonctionnement](cours/fonctionnement.md) : cheminement d'une trame, configuration IOS, commandes de vérification.
- [Cours — Schémas et diagrammes](cours/schemas/diagrammes.md) : représentations graphiques du taguage et de la topologie.
- [TP 01 — VLAN et trunk entre deux commutateurs](labs/TP-01/README.md) : objectif, matériel, étapes, vérifications et résultats attendus.
  - [Topologie du TP](labs/TP-01/topology.md)
  - [Plan d'adressage du TP](labs/TP-01/addressing.md)
  - [Configurations IOS commentées](labs/TP-01/configurations/running-config.txt)
- [Exercices](exercices/questions.md) : 5 exercices d'application.
- [Corrigés des exercices](exercices/corrections.md) : corrigés détaillés et commandes IOS.
- [Évaluation](evaluation/evaluation.md) : 10 questions, scénario de dépannage et grille sur 20.
- [Ressources et références](ressources/references.md) : documentation Cisco, normes et chapitres voisins.

---

[← 06. Configuration de base d'un switch Cisco IOS](../chapitre-06/README.md) · [Phase 2](../../phases/phase-02.md) · [Sommaire](../../README.md) · [08. Routage inter-VLAN →](../chapitre-08/README.md)
