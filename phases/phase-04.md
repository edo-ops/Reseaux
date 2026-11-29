# Phase 4 — Services et sécurité réseau

**Niveau** : intermédiaire à avancé · **Durée estimée** : 12 à 14 h · **Environnement** : Cisco Packet Tracer 8.x

## Objectif de la phase

Sécuriser une infrastructure : contrôler l'accès administratif, filtrer le trafic, chiffrer les échanges inter-sites avec GRE/IPsec, activer HTTPS avec certificats, réserver de la bande passante avec la QoS, rendre la passerelle redondante et superviser les équipements.

## Chapitres

| N° | Chapitre | Prérequis |
|---|---|---|
| 18 | [Sécurité de base et accès distant SSH](../chapitres/chapitre-18/README.md) | Phase 3 |
| 19 | [Filtrage avancé et pare-feu Cisco](../chapitres/chapitre-19/README.md) | Chapitre 17 |
| 20 | [VPN GRE et IPsec site-à-site](../chapitres/chapitre-20/README.md) | Chapitre 14 |
| 21 | [PKI, TLS et HTTPS sur équipements Cisco](../chapitres/chapitre-21/README.md) | Chapitre 18 |
| 22 | [QoS avec MQC](../chapitres/chapitre-22/README.md) | Chapitre 17 |
| 23 | [Haute disponibilité HSRP et VRRP](../chapitres/chapitre-23/README.md) | Chapitre 14 |
| 24 | [Supervision SNMP, syslog et NTP](../chapitres/chapitre-24/README.md) | Chapitre 18 |

## Compétences acquises

- durcir l'accès console et VTY et imposer SSH v2 ;
- écrire des ACL de protection avec journalisation et anti-spoofing ;
- monter un tunnel GRE protégé par ISAKMP/IPsec et lire les SA ;
- générer une clé RSA et activer HTTPS sur un équipement ;
- appliquer une politique QoS MQC et interpréter ses compteurs ;
- configurer HSRP/VRRP et superviser via SNMP, syslog et NTP.

## Projet de phase

**Sécuriser une infrastructure multisite.** Deux sites reliés par GRE/IPsec, ACL sur les WAN, SSH obligatoire, HTTPS interne, HSRP et supervision centralisée. Cahier des charges : [projets/projet-05-infrastructure-securisee/README.md](../projets/projet-05-infrastructure-securisee/README.md).

## Livrables attendus

1. Plan de sécurité (flux autorisés/refusés, ACL associées).
2. Paramètres ISAKMP/IPsec et preuve de SA actives.
3. Résultats de `show ip ssh`, `show access-lists`, `show standby brief`.
4. Test de bascule de passerelle et journal des événements.
5. Configuration SNMP/syslog/NTP et capture de `show ntp status`.

---

[← Phase 3 — Routage et interconnexion](phase-03.md) · [Phase 5 — Administration et ingénierie IOS →](phase-05.md)
