# Phase 2 — Switching et infrastructures LAN

**Niveau** : débutant à intermédiaire · **Durée estimée** : 10 à 12 h · **Environnement** : Cisco Packet Tracer 8.x

## Objectif de la phase

Construire un LAN d'entreprise structuré : configurer un switch IOS, séparer les services avec des VLAN, transporter ces VLAN sur des trunks, assurer la redondance Layer 2 avec STP/RSTP et EtherChannel, puis fournir DHCP et DNS aux postes.

## Chapitres

| N° | Chapitre | Prérequis |
|---|---|---|
| 06 | [Configuration de base d'un switch Cisco IOS](../chapitres/chapitre-06/README.md) | Phase 1 |
| 07 | [VLAN et trunk 802.1Q](../chapitres/chapitre-07/README.md) | Chapitre 06 |
| 08 | [Routage inter-VLAN](../chapitres/chapitre-08/README.md) | Chapitre 07 |
| 09 | [STP et RSTP](../chapitres/chapitre-09/README.md) | Chapitre 07 |
| 10 | [EtherChannel et agrégation de liens](../chapitres/chapitre-10/README.md) | Chapitre 09 |
| 11 | [DHCP et DNS avec Cisco IOS et Packet Tracer](../chapitres/chapitre-11/README.md) | Chapitre 08 |

## Compétences acquises

- configurer un switch et sécuriser son accès administratif ;
- créer des VLAN, poser un trunk 802.1Q et contrôler les VLAN autorisés ;
- acheminer le trafic entre VLAN avec une sous-interface ou une SVI ;
- expliquer l'élection du root bridge et protéger les ports d'accès ;
- agréger des liens avec LACP et fournir DHCP/DNS aux clients.

## Projet de phase

**Concevoir le réseau d'une entreprise avec plusieurs services.** VLAN Utilisateurs/Serveurs, trunk, inter-VLAN routing, pool DHCP IOS et serveur DNS Packet Tracer. Cahier des charges : [projets/projet-02-reseau-pme/README.md](../projets/projet-02-reseau-pme/README.md).

## Livrables attendus

1. Topologie Packet Tracer complète et sauvegardée.
2. Tableau VLAN (numéro, nom, ports, passerelle).
3. Configurations commentées du routeur et des switches.
4. Résultats des commandes `show vlan brief`, `show interfaces trunk`, `show spanning-tree`, `show ip dhcp binding`.
5. Tests de connectivité inter-VLAN et de résolution DNS.

---

[← Phase 1 — Fondamentaux](phase-01.md) · [Phase 3 — Routage et interconnexion →](phase-03.md)
