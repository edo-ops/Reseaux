[← 12. Tables de routage et routes statiques](../chapitre-12/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [14. OSPF mono-zone →](../chapitre-14/README.md)

---

---

---

# 13. RIP et EIGRP

Ce chapitre présente deux protocoles de routage dynamique de type « vecteur distance » : RIP ( Routing Information Protocol ) et EIGRP ( Enhanced Interior Gateway Routing Protocol ). Il explique la construction de la table de routage, les mécanismes anti-boucles, les métriques et la convergence, puis les compare sur un même TP dans Packet Tracer.

## Objectifs pédagogiques

- Expliquer le fonctionnement d'un algorithme à vecteur distance et la notion de métrique.
- Décrire le rôle de split horizon, poison reverse, holddown timer et triggered update.
- Configurer RIP version 2 et EIGRP sur des routeurs Cisco IOS.
- Interpréter `show ip protocols`, `show ip rip database` et `show ip eigrp topology`.
- Comparer la convergence RIP et EIGRP après la coupure d'un lien.

## Prérequis

- Chapitre 12 — Tables de routage et routes statiques.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

Environ 4 heures : 1 h 30 de cours, 1 h 30 de TP, 45 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours : concepts](cours/concepts.md)
- [Cours : fonctionnement](cours/fonctionnement.md)
- [Cours : schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 : comparer RIP et EIGRP](labs/TP-01/README.md)
- [TP-01 : topologie](labs/TP-01/topology.md)
- [TP-01 : plan d'adressage](labs/TP-01/addressing.md)
- [TP-01 : configurations running-config](labs/TP-01/configurations/running-config.txt)
- [Exercices](exercices/questions.md)
- [Corrigés des exercices](exercices/corrections.md)
- [Évaluation](evaluation/evaluation.md)
- [Ressources et références](ressources/references.md)

---

[← 12. Tables de routage et routes statiques](../chapitre-12/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [14. OSPF mono-zone →](../chapitre-14/README.md)
