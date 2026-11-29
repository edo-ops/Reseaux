# Phase 1 — Les fondamentaux des réseaux

**Niveau** : débutant · **Durée estimée** : 8 à 10 h · **Environnement** : Cisco Packet Tracer 8.x

## Objectif de la phase

Comprendre comment les équipements communiquent avant de les configurer : modèle OSI et TCP/IP, encapsulation, Ethernet et ARP, adressage IPv4/IPv6, puis les transports TCP, UDP et ICMP.

## Chapitres

| N° | Chapitre | Prérequis |
|---|---|---|
| 01 | [Introduction aux réseaux et modèles OSI/TCP-IP](../chapitres/chapitre-01/README.md) | Aucun |
| 02 | [Ethernet, adresses MAC et ARP](../chapitres/chapitre-02/README.md) | Chapitre 01 |
| 03 | [Adressage IPv4, masques et subnetting](../chapitres/chapitre-03/README.md) | Chapitre 02 |
| 04 | [TCP, UDP et ICMP](../chapitres/chapitre-04/README.md) | Chapitre 03 |
| 05 | [Introduction à IPv6 sur Cisco IOS](../chapitres/chapitre-05/README.md) | Chapitre 03 |

## Compétences acquises

À l'issue de cette phase, vous savez :

- décrire le chemin d'une trame et d'un paquet à travers les couches ;
- lire une table MAC et un cache ARP sur un switch Cisco ;
- calculer un réseau, un broadcast et un découpage en sous-réseaux ;
- justifier le choix de TCP ou UDP selon le service ;
- configurer une adresse IPv4 ou IPv6 sur une interface IOS et vérifier la connectivité.

## Projet de phase

**Construire un petit réseau local fonctionnel.** Deux PC et un switch 2960 : plan d'adressage, configuration des postes, vérification ARP/MAC, ping et documentation. Le cahier des charges est dans [projets/projet-01-reseau-domestique/README.md](../projets/projet-01-reseau-domestique/README.md).

## Livrables attendus

1. Fichier `.pkt` avec la topologie et les configurations sauvegardées.
2. Tableau d'adressage des équipements.
3. Captures des commandes `show ip interface brief`, `show mac address-table`, `show arp` et `ping`.
4. Courte note expliquant le trajet d'une trame entre les deux PC.

---

[← Sommaire général](../README.md) · [Phase 2 — Switching et LAN →](phase-02.md)
