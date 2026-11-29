[← 18. Sécurité de base et accès distant SSH](../chapitre-18/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [20. VPN GRE et IPsec site-à-site →](../chapitre-20/README.md)

---

# 19. Filtrage avancé et pare-feu Cisco

## Objectifs pédagogiques

- Distinguer une ACL étendue d'une ACL standard et justifier son emplacement sur un routeur Cisco IOS.
- Écrire, appliquer et interpréter une ACL étendue nommée avec journalisation `log`.
- Construire des règles anti-spoofing fondées sur les préfixes RFC 1918, les bogons et `ip verify unicast reverse-path`.
- Décrire l'architecture d'un pare-feu Cisco de type zone-based firewall : zones, zone-pairs, class-map et policy-map d'inspection.
- Identifier les pièges classiques : ordre des règles, carte implicite, modification d'une ACL en service et filtrage du trafic de gestion.

## Prérequis

- Chapitre 17 — ACL standards et étendues.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

3 heures : 1 h de cours, 1 h 30 de TP guidé, 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts clés](cours/concepts.md)
- [Cours — Fonctionnement détaillé](cours/fonctionnement.md)
- [Schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 — Filtrage entrant avec une ACL WAN_IN](labs/TP-01/README.md)
- [TP-01 — Topologie](labs/TP-01/topology.md)
- [TP-01 — Plan d'adressage](labs/TP-01/addressing.md)
- [TP-01 — Configurations running-config](labs/TP-01/configurations/running-config.txt)
- [Exercices — Questions](exercices/questions.md)
- [Exercices — Corrections](exercices/corrections.md)
- [Évaluation](evaluation/evaluation.md)
- [Ressources et références](ressources/references.md)

---

[← 18. Sécurité de base et accès distant SSH](../chapitre-18/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [20. VPN GRE et IPsec site-à-site →](../chapitre-20/README.md)
