[← 15. OSPF multi-zones et redistribution](../chapitre-15/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [17. ACL standards et étendues →](../chapitre-17/README.md)

---

---

---

# 16. NAT et PAT

## Objectifs pédagogiques

- Distinguer les adresses inside local, inside global, outside local et outside global.
- Configurer le NAT statique, le NAT dynamique par pool et le PAT avec `overload`.
- Publier un serveur HTTP interne sur un port externe avec une traduction statique TCP.
- Vérifier et purger les traductions avec `show ip nat translations`, `show ip nat statistics` et `clear ip nat translation *`.
- Diagnostiquer une traduction absente en contrôlant les interfaces `ip nat inside` / `ip nat outside` et l'ACL de traduction.

## Prérequis

- Chapitre 12 — Tables de routage et routes statiques.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

Environ 3 h : 1 h de cours, 1 h 30 de TP et 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Concepts : NAT et PAT](cours/concepts.md)
- [Fonctionnement : traductions sur Cisco IOS](cours/fonctionnement.md)
- [Diagrammes et schémas](cours/schemas/diagrammes.md)
- [TP 01 : PAT et publication HTTP dans Packet Tracer](labs/TP-01/README.md)
- [Topologie du TP 01](labs/TP-01/topology.md)
- [Plan d'adressage du TP 01](labs/TP-01/addressing.md)
- [Running-config commenté du TP 01](labs/TP-01/configurations/running-config.txt)
- [Exercices : 5 questions](exercices/questions.md)
- [Corrigés détaillés](exercices/corrections.md)
- [Évaluation : 10 questions, grille et scénario](evaluation/evaluation.md)
- [Références et ressources](ressources/references.md)

---

[← 15. OSPF multi-zones et redistribution](../chapitre-15/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [17. ACL standards et étendues →](../chapitre-17/README.md)
