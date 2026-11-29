[← 17. ACL standards et étendues](../chapitre-17/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [19. Filtrage avancé et pare-feu Cisco →](../chapitre-19/README.md)

---

---

---

# 18. Sécurité de base et accès distant SSH

## Objectifs pédagogiques

- Durcir l'accès local d'un routeur Cisco avec `enable secret` et `service password-encryption`.
- Limiter les tentatives de connexion infructueuses avec `login block-for`.
- Créer un compte local `username ... secret` et l'utiliser sur les lignes VTY avec `login local`.
- Générer une paire de clés RSA et activer exclusivement SSH version 2 avec `transport input ssh`.
- Vérifier le service SSH, les sessions ouvertes et les informations CDP diffusées avec `show ip ssh`, `show users` et `show cdp neighbors detail`.

## Prérequis

- Chapitre 06 — Configuration de base d'un switch Cisco IOS.
- Chapitre 12 — Tables de routage et routes statiques.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

Environ 3 h : 1 h de cours, 1 h 30 de TP et 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Concepts : sécurité de base et SSH](cours/concepts.md)
- [Fonctionnement : durcissement et configuration SSH](cours/fonctionnement.md)
- [Diagrammes et schémas](cours/schemas/diagrammes.md)
- [TP 01 : connexion SSH à R1 depuis un PC Packet Tracer](labs/TP-01/README.md)
- [Topologie du TP 01](labs/TP-01/topology.md)
- [Plan d'adressage du TP 01](labs/TP-01/addressing.md)
- [Running-config commenté du TP 01](labs/TP-01/configurations/running-config.txt)
- [Exercices : 5 questions](exercices/questions.md)
- [Corrigés détaillés](exercices/corrections.md)
- [Évaluation : 10 questions, grille et scénario](evaluation/evaluation.md)
- [Références et ressources](ressources/references.md)

---

[← 17. ACL standards et étendues](../chapitre-17/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [19. Filtrage avancé et pare-feu Cisco →](../chapitre-19/README.md)
