[← 21. PKI, TLS et HTTPS sur équipements Cisco](../chapitre-21/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [23. Haute disponibilité HSRP et VRRP →](../chapitre-23/README.md)

---

---

---

# 22. QoS avec MQC

La QoS (Quality of Service) ne crée pas de bande passante : elle décide quel trafic passe en priorité, quel trafic est limité et quel trafic est mis en forme. Le MQC (Modular QoS CLI) est la méthode Cisco IOS pour décrire cette décision en trois objets réutilisables.

## Objectifs pédagogiques

- Distinguer classification, marquage DSCP (EF, AF) et traitement en file d'attente.
- Construire une chaîne MQC complète : `class-map`, `policy-map`, `service-policy`.
- Comparer `priority`, `bandwidth`, `police` et `shape` selon l'objectif visé.
- Vérifier et interpréter une politique avec `show policy-map interface`.
- Connaître les limites du support QoS dans Cisco Packet Tracer.

## Prérequis

- Chapitre 17 — ACL standards et étendues.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

**Environ 2 h** : 45 min de cours, 45 min de TP, 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts et modèles DiffServ](cours/concepts.md)
- [Cours — Fonctionnement du MQC](cours/fonctionnement.md)
- [Cours — Schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 — Prioriser une classe DSCP EF](labs/TP-01/README.md)
  - [Topologie du TP](labs/TP-01/topology.md)
  - [Plan d'adressage](labs/TP-01/addressing.md)
  - [Configurations IOS commentées](labs/TP-01/configurations/running-config.txt)
- [Exercices](exercices/questions.md)
- [Corrigés détaillés](exercices/corrections.md)
- [Évaluation](evaluation/evaluation.md)
- [Références et liens utiles](ressources/references.md)

---

[← 21. PKI, TLS et HTTPS sur équipements Cisco](../chapitre-21/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [23. Haute disponibilité HSRP et VRRP →](../chapitre-23/README.md)
