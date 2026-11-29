[← 22. QoS avec MQC](../chapitre-22/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [24. Supervision SNMP, syslog et NTP →](../chapitre-24/README.md)

---

---

---

# 23. Haute disponibilité HSRP et VRRP

La passerelle par défaut est un point de défaillance unique : si le routeur tombe, les postes ne sortent plus. HSRP et VRRP résolvent ce problème en partageant une **adresse IP virtuelle** entre deux routeurs, avec bascule automatique.

## Objectifs pédagogiques

- Expliquer le principe de la passerelle virtuelle et de la redondance de premier saut.
- Distinguer les rôles HSRP (`Active`, `Standby`) et VRRP (`Master`, `Backup`).
- Configurer la priorité, le `preempt` et le suivi d'interface avec `track`.
- Vérifier l'état du groupe avec `show standby brief` et `show vrrp`.
- Réaliser une bascule contrôlée par `shutdown` dans Cisco Packet Tracer.

## Prérequis

- Chapitre 14 — OSPF mono-zone.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

**Environ 2 h** : 45 min de cours, 45 min de TP, 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts de redondance](cours/concepts.md)
- [Cours — Fonctionnement HSRP et VRRP](cours/fonctionnement.md)
- [Cours — Schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 — Bascule HSRP vers la passerelle virtuelle](labs/TP-01/README.md)
  - [Topologie du TP](labs/TP-01/topology.md)
  - [Plan d'adressage](labs/TP-01/addressing.md)
  - [Configurations IOS commentées](labs/TP-01/configurations/running-config.txt)
- [Exercices](exercices/questions.md)
- [Corrigés détaillés](exercices/corrections.md)
- [Évaluation](evaluation/evaluation.md)
- [Références et liens utiles](ressources/references.md)

---

[← 22. QoS avec MQC](../chapitre-22/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [24. Supervision SNMP, syslog et NTP →](../chapitre-24/README.md)
