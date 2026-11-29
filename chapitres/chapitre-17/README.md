[← 16. NAT et PAT](../chapitre-16/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [18. Sécurité de base et accès distant SSH →](../chapitre-18/README.md)

---

---

---

# 17. ACL standards et étendues

## Objectifs pédagogiques

- Expliquer le traitement séquentiel d'une ACL et la portée du `deny` implicite final.
- Calculer un masque générique (wildcard) et le différencier d'un masque de sous-réseau.
- Choisir entre ACL standard et ACL étendue selon le critère à filtrer et l'emplacement de l'ACL.
- Écrire des ACL nommées avec `ip access-list` et les appliquer avec `ip access-group`.
- Contrôler une configuration avec `show access-lists` et mettre en place une règle anti-spoofing.

## Prérequis

- Chapitre 12 — Tables de routage et routes statiques.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

Environ 3 h : 1 h de cours, 1 h 30 de TP et 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Concepts : ACL standards et étendues](cours/concepts.md)
- [Fonctionnement : écriture et application des ACL](cours/fonctionnement.md)
- [Diagrammes et schémas](cours/schemas/diagrammes.md)
- [TP 01 : filtrer HTTP, HTTPS et ICMP dans Packet Tracer](labs/TP-01/README.md)
- [Topologie du TP 01](labs/TP-01/topology.md)
- [Plan d'adressage du TP 01](labs/TP-01/addressing.md)
- [Running-config commenté du TP 01](labs/TP-01/configurations/running-config.txt)
- [Exercices : 5 questions](exercices/questions.md)
- [Corrigés détaillés](exercices/corrections.md)
- [Évaluation : 10 questions, grille et scénario](evaluation/evaluation.md)
- [Références et ressources](ressources/references.md)

---

[← 16. NAT et PAT](../chapitre-16/README.md) · [Phase 3](../../phases/phase-03.md) · [Sommaire](../../README.md) · [18. Sécurité de base et accès distant SSH →](../chapitre-18/README.md)
