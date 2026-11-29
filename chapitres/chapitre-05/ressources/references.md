# Ressources et références — Introduction à IPv6

## Documentation Cisco officielle

- [Cisco IOS IPv6 Configuration Guide](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipv6/configuration/15-2mt/ip6-15-2mt-book.html)
- [Cisco IOS IPv6 Command Reference](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipv6/command/ipv6-cr-book.html)
- [Cisco Packet Tracer — page officielle](https://www.netacad.com/cisco-packet-tracer)
- [Comprendre les Router Advertisements IPv6 sur Cisco IOS](https://www.cisco.com/c/en/us/support/docs/ip/ip-version-6-ipv6/113141-06.html)

## RFC de référence

- [RFC 4291 — IPv6 Addressing Architecture](https://www.rfc-editor.org/rfc/rfc4291)
- [RFC 4443 — ICMPv6](https://www.rfc-editor.org/rfc/rfc4443)
- [RFC 4861 — Neighbor Discovery for IPv6](https://www.rfc-editor.org/rfc/rfc4861)
- [RFC 4862 — IPv6 Stateless Address Autoconfiguration](https://www.rfc-editor.org/rfc/rfc4862)
- [RFC 3849 — IPv6 Address Prefix Reserved for Documentation](https://www.rfc-editor.org/rfc/rfc3849)

## Commandes Cisco IOS utiles du chapitre

| Commande | Usage |
| --- | --- |
| `ipv6 unicast-routing` | Active le routage IPv6 et les RA |
| `ipv6 address ... /64` | Configure une adresse globale |
| `ipv6 address fe80::1 link-local` | Fixe l'adresse link-local annoncée |
| `show ipv6 interface brief` | État et adresses des interfaces |
| `show ipv6 route` | Table de routage IPv6 |
| `ping ipv6` | Test de connectivité IPv6 |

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

- [← Chapitre 04 — TCP, UDP et ICMP](../../chapitre-04/README.md)
- [Chapitre 06 — Configuration de base d'un switch Cisco IOS →](../../chapitre-06/README.md)

## Sommaire général

- [Retour au sommaire du cours](../../../README.md)
- [Phase 1](../../../phases/phase-01.md)
