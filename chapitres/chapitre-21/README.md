[← 20. VPN GRE et IPsec site-à-site](../chapitre-20/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [22. QoS avec MQC →](../chapitre-22/README.md)

---

# 21. PKI, TLS et HTTPS sur équipements Cisco

## Objectifs pédagogiques

- Expliquer le rôle d'une paire de clés RSA, d'une autorité de certification et d'un certificat X.509.
- Générer et inspecter une clé RSA sur Cisco IOS avec `crypto key generate rsa` et `show crypto key mypubkey rsa`.
- Décrire le cycle de vie d'un certificat et le rôle d'un `crypto pki trustpoint` en aperçu.
- Activer l'accès HTTPS à un routeur avec `ip http secure-server` et une authentification locale.
- Activer les services HTTPS et FTPS d'un serveur Packet Tracer et valider l'accès depuis un poste client.

## Prérequis

- Chapitre 18 — Sécurité de base et accès distant SSH.
- Cisco Packet Tracer 8.x et la navigation de base dans le CLI IOS.

## Durée estimée

3 heures : 1 h de cours, 1 h 30 de TP guidé, 30 min d'exercices et d'évaluation.

## Sommaire du chapitre

- [Cours — Concepts clés](cours/concepts.md)
- [Cours — Fonctionnement détaillé](cours/fonctionnement.md)
- [Schémas et diagrammes](cours/schemas/diagrammes.md)
- [TP-01 — HTTPS sur routeur et serveur Packet Tracer](labs/TP-01/README.md)
- [TP-01 — Topologie](labs/TP-01/topology.md)
- [TP-01 — Plan d'adressage](labs/TP-01/addressing.md)
- [TP-01 — Configurations running-config](labs/TP-01/configurations/running-config.txt)
- [Exercices — Questions](exercices/questions.md)
- [Exercices — Corrections](exercices/corrections.md)
- [Évaluation](evaluation/evaluation.md)
- [Ressources et références](ressources/references.md)

---

[← 20. VPN GRE et IPsec site-à-site](../chapitre-20/README.md) · [Phase 4](../../phases/phase-04.md) · [Sommaire](../../README.md) · [22. QoS avec MQC →](../chapitre-22/README.md)
