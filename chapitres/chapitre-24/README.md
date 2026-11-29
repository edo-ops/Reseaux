[← 23. Haute disponibilité HSRP et VRRP](../chapitre-23/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [25. Administration IOS avancée →](../chapitre-25/README.md)

---

---

---

# 24. Supervision SNMP, syslog et NTP

Un réseau exploré à la main n'est pas un réseau supervisé. SNMP interroge les équipements, syslog centralise les événements, et NTP synchronise les horloges pour que les journaux soient corrélables.

## Objectifs pédagogiques

- Configurer une communauté SNMP en lecture seule (`RO`) et comprendre le risque d'une communauté `RW`.
- Activer l'envoi de traps SNMP vers un serveur de supervision.
- Centraliser les messages système avec `logging host` et filtrer par `logging trap`.
- Synchroniser l'horloge d'un routeur avec `ntp server` et connaître `ntp master`.
- Interpréter `show logging`, `show ntp status`, `show ntp associations`, `show processes cpu history` et `show interfaces counters errors`.

## Prérequis

- Chapitre 18 — Sécurité de base et accès distant SSH.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

**Environ 2 h** : 45 min de cours, 45 min de TP, 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts de supervision](cours/concepts.md)
- [Cours — Fonctionnement SNMP, syslog et NTP](cours/fonctionnement.md)
- [Cours — Schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 — Superviser R1 depuis un serveur PT](labs/TP-01/README.md)
  - [Topologie du TP](labs/TP-01/topology.md)
  - [Plan d'adressage](labs/TP-01/addressing.md)
  - [Configurations IOS commentées](labs/TP-01/configurations/running-config.txt)
- [Exercices](exercices/questions.md)
- [Corrigés détaillés](exercices/corrections.md)
- [Évaluation](evaluation/evaluation.md)
- [Références et liens utiles](ressources/references.md)

---

[← 23. Haute disponibilité HSRP et VRRP](../chapitre-23/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [25. Administration IOS avancée →](../chapitre-25/README.md)
