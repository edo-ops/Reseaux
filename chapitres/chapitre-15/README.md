[← 14. OSPF mono-zone](../chapitre-14/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [16. NAT et PAT →](../chapitre-16/README.md)

---

---

---

# 15. OSPF multi-zones et redistribution

Ce chapitre étend OSPF à plusieurs zones : backbone area 0, routeur ABR, résumé inter-zones, routes externes redistribuées et diffusion d'une route par défaut. Il présente aussi les limites de Cisco Packet Tracer face à certaines commandes OSPF avancées.

## Objectifs pédagogiques

- Expliquer le rôle de l'area 0, du routeur ABR et du chemin inter-zones par le backbone.
- Configurer un ABR entre l'area 0 et l'area 10 avec `network ... area`.
- Résumer des préfixes avec `area range` et redistribuer une route statique avec `redistribute static subnets`.
- Diffuser une route par défaut avec `default-information originate`.
- Identifier les limitations de Packet Tracer et employer des commandes de vérification de repli.

## Prérequis

- Chapitre 14 — OSPF mono-zone.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

Environ 4 h 30 : 1 h 45 de cours, 1 h 45 de TP, 1 h d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours : concepts](cours/concepts.md)
- [Cours : fonctionnement](cours/fonctionnement.md)
- [Cours : schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 : ABR, résumé et redistribution](labs/TP-01/README.md)
- [TP-01 : topologie](labs/TP-01/topology.md)
- [TP-01 : plan d'adressage](labs/TP-01/addressing.md)
- [TP-01 : configurations running-config](labs/TP-01/configurations/running-config.txt)
- [Exercices](exercices/questions.md)
- [Corrigés des exercices](exercices/corrections.md)
- [Évaluation](evaluation/evaluation.md)
- [Ressources et références](ressources/references.md)

---

[← 14. OSPF mono-zone](../chapitre-14/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [16. NAT et PAT →](../chapitre-16/README.md)
