[← 25. Administration IOS avancée](../chapitre-25/README.md) · [Phase 5](../../phases/phase-05.md) · [Sommaire](../../README.md) · [27. Méthodologie de dépannage et documentation réseau →](../chapitre-27/README.md)

---

---

---

# 26. Modèles de configuration, archivage et cohérence

## Objectifs pédagogiques

- Comprendre le rôle de la fonction `archive` et du journal `log config` dans la traçabilité des changements IOS.
- Créer des snapshots de configuration, les comparer avec `show archive config differences` et revenir à une version antérieure par restauration.
- Rédiger des modèles de configuration IOS commentés pour routeurs et switches, avec des conventions de nommage homogènes.
- Contrôler la cohérence d'une configuration avant déploiement à l'aide des filtres `show running-config | section` et `| include`.
- Savoir distinguer une fusion (`copy ... running-config`) d'un remplacement complet (`configure replace`).

## Prérequis

- Chapitre 25 — Administration IOS avancée.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

Environ 2 h 30 : 45 min de cours, 1 h 15 de TP, 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts et théorie](cours/concepts.md)
- [Cours — Fonctionnement et mécanismes](cours/fonctionnement.md)
- [Cours — Schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 — Archivage, comparaison et restauration](labs/TP-01/README.md)
- [TP-01 — Topologie](labs/TP-01/topology.md)
- [TP-01 — Plan d'adressage](labs/TP-01/addressing.md)
- [TP-01 — Configurations IOS](labs/TP-01/configurations/running-config.txt)
- [Exercices — Questions](exercices/questions.md)
- [Exercices — Corrigés](exercices/corrections.md)
- [Évaluation — QCM et scénario](evaluation/evaluation.md)
- [Ressources — Références](ressources/references.md)

---

[← 25. Administration IOS avancée](../chapitre-25/README.md) · [Phase 5](../../phases/phase-05.md) · [Sommaire](../../README.md) · [27. Méthodologie de dépannage et documentation réseau →](../chapitre-27/README.md)
