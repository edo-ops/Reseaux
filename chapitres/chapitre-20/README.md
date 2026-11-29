[← 19. Filtrage avancé et pare-feu Cisco](../chapitre-19/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [21. PKI, TLS et HTTPS sur équipements Cisco →](../chapitre-21/README.md)

---

# 20. VPN GRE et IPsec site-à-site

## Objectifs pédagogiques

- Expliquer le rôle complémentaire du tunnel GRE et de la protection IPsec dans un lien site à site.
- Configurer une interface `Tunnel` Cisco IOS avec `tunnel source`, `tunnel destination` et `tunnel mode gre ip`.
- Négocier une association ISAKMP de phase 1 et une association IPsec de phase 2 avec `crypto isakmp policy`, `crypto isakmp key`, `crypto ipsec transform-set` et `crypto map`.
- Construire une ACL de trafic intéressant symétrique et la faire correspondre au crypto map.
- Vérifier le tunnel avec `show crypto isakmp sa`, `show crypto ipsec sa` et ajuster MTU et MSS pour éviter la fragmentation.

## Prérequis

- Chapitre 14 — OSPF mono-zone.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

3 h 30 : 1 h de cours, 2 h de TP guidé, 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts clés](cours/concepts.md)
- [Cours — Fonctionnement détaillé](cours/fonctionnement.md)
- [Schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 — Tunnel GRE protégé entre deux sites](labs/TP-01/README.md)
- [TP-01 — Topologie](labs/TP-01/topology.md)
- [TP-01 — Plan d'adressage](labs/TP-01/addressing.md)
- [TP-01 — Configurations running-config](labs/TP-01/configurations/running-config.txt)
- [Exercices — Questions](exercices/questions.md)
- [Exercices — Corrections](exercices/corrections.md)
- [Évaluation](evaluation/evaluation.md)
- [Ressources et références](ressources/references.md)

---

[← 19. Filtrage avancé et pare-feu Cisco](../chapitre-19/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [21. PKI, TLS et HTTPS sur équipements Cisco →](../chapitre-21/README.md)
