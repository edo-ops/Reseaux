# Projets pratiques

Six projets à complexité croissante, du réseau domestique au système d'information multisite complet. Chaque projet fournit un **cahier des charges**, des **contraintes**, des **tests d'acceptation** et une **grille d'évaluation**. Les pistes de correction sont placées dans une section distincte, à ne consulter qu'après avoir tenté le projet.

| Projet | Difficulté | Compétences | Chapitres utiles |
|---|---|---|---|
| [Réseau domestique](projet-01-reseau-domestique/README.md) | Débutant | IP, DHCP, DNS | 01, 02, 03, 11 |
| [Réseau PME](projet-02-reseau-pme/README.md) | Débutant | VLAN, switching | 06, 07, 08, 09 |
| [Réseau multi-bâtiments](projet-03-multi-batiments/README.md) | Intermédiaire | Routage, OSPF | 12, 13, 14 |
| [Interconnexion de sites](projet-04-interconnexion-sites/README.md) | Intermédiaire | VPN, NAT | 16, 17, 20 |
| [Infrastructure sécurisée](projet-05-infrastructure-securisee/README.md) | Avancé | ACL, PKI, HTTPS | 18, 19, 21, 23, 24 |
| [SI multisite complet](projet-06-si-multisite/README.md) | Expert | Architecture, HA, BGP, supervision | 15, 23, 24, 28, 29, 30 |

## Convention commune

1. Créer un fichier `.pkt` par projet et sauvegarder les configurations avec `copy running-config startup-config`.
2. Production attendue : schéma Mermaid, plan d'adressage, configurations commentées, sorties des commandes `show`, compte rendu de recette.
3. Évaluation sur 100 points : conception 25, configuration 35, tests 20, documentation 10, dépannage 10.
4. Les tests d'acceptation sont **binaires** : réussi / non réussi, avec la commande de vérification associée.

---

[← Sommaire général](../README.md) · [Phase 1 — Fondamentaux →](../phases/phase-01.md)
