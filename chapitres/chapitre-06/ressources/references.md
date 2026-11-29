# Ressources et références — Configuration de base d'un switch

## Documentation Cisco officielle

- [Cisco IOS Switch Configuration Guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960/software/release/12-2_55_se/configuration/guide/scg2960.html)
- [Cisco IOS Command Reference — Catalyst 2960](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960/software/release/12-2_55_se/command/reference/2960cr.html)
- [Configurer SSH sur les switches Cisco Catalyst — Cisco Support](https://www.cisco.com/c/en/us/support/docs/security/secure-shell/81213-password-ssh-00.html)
- [Cisco Packet Tracer — page officielle](https://www.netacad.com/cisco-packet-tracer)

## RFC de référence

- [RFC 4251 — The Secure Shell Protocol Architecture](https://www.rfc-editor.org/rfc/rfc4251)
- [RFC 4252 — The Secure Shell Authentication Protocol](https://www.rfc-editor.org/rfc/rfc4252)
- [RFC 4253 — The Secure Shell Transport Layer Protocol](https://www.rfc-editor.org/rfc/rfc4253)

## Commandes Cisco IOS utiles du chapitre

| Commande | Usage |
| --- | --- |
| `hostname` | Définit le nom du switch |
| `no ip domain-lookup` | Désactive la résolution DNS des commandes |
| `enable secret` | Protège le mode EXEC privilégié |
| `crypto key generate rsa modulus 1024` | Génère la paire de clés SSH |
| `ip ssh version 2` | Force SSH version 2 |
| `transport input ssh` | Restreint les lignes VTY à SSH |
| `show running-config` | Affiche la configuration active |
| `copy running-config startup-config` | Sauvegarde la configuration |

## Fichiers du chapitre

- [Sommaire du chapitre](../README.md)
- [Concepts](../cours/concepts.md)
- [Fonctionnement](../cours/fonctionnement.md)
- [Diagrammes](../cours/schemas/diagrammes.md)
- [TP guidé](../labs/TP-01/README.md)
- [Plan d’adressage](../labs/TP-01/addressing.md)
- [Exercices](../exercices/questions.md)
- [Corrigés détaillés](../exercices/corrections.md)
- [Évaluation](../evaluation/evaluation.md)

## Chapitres voisins

- [← Chapitre 05 — Introduction à IPv6 sur Cisco IOS](../../chapitre-05/README.md)
- [Chapitre 07 — VLAN et trunk 802.1Q →](../../chapitre-07/README.md)

## Sommaire général

- [Retour au sommaire du cours](../../../README.md)
- [Phase 2](../../../phases/phase-02.md)
