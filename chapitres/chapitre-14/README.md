[← 13. RIP et EIGRP](../chapitre-13/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [15. OSPF multi-zones et redistribution →](../chapitre-15/README.md)

---

---

---

# 14. OSPF mono-zone

Ce chapitre étudie OSPF ( Open Shortest Path First ), protocole de routage à état de lien utilisé dans une seule zone ( area 0 ). Il couvre l'élection du router-id, la formation des voisinages, l'élection du DR/BDR, la base de données LSA et le calcul du plus court chemin, puis met en œuvre un TP dans Packet Tracer.

## Objectifs pédagogiques

- Distinguer un algorithme à état de lien d'un algorithme à vecteur distance.
- Expliquer l'élection du router-id et les états d'un voisinage OSPF.
- Décrire le rôle du DR et du BDR sur un segment broadcast.
- Configurer `router ospf 1`, `network ... area 0` et `passive-interface`.
- Vérifier l'adjacence et interpréter `show ip ospf neighbor`, `show ip ospf database` et `show ip route ospf`.

## Prérequis

- Chapitre 13 — RIP et EIGRP.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

Environ 4 heures : 1 h 30 de cours, 1 h 30 de TP, 45 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours : concepts](cours/concepts.md)
- [Cours : fonctionnement](cours/fonctionnement.md)
- [Cours : schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 : adjacence OSPF en area 0](labs/TP-01/README.md)
- [TP-01 : topologie](labs/TP-01/topology.md)
- [TP-01 : plan d'adressage](labs/TP-01/addressing.md)
- [TP-01 : configurations running-config](labs/TP-01/configurations/running-config.txt)
- [Exercices](exercices/questions.md)
- [Corrigés des exercices](exercices/corrections.md)
- [Évaluation](evaluation/evaluation.md)
- [Ressources et références](ressources/references.md)

---

[← 13. RIP et EIGRP](../chapitre-13/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [15. OSPF multi-zones et redistribution →](../chapitre-15/README.md)
