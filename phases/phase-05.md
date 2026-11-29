# Phase 5 — Administration et ingénierie Cisco IOS

**Niveau** : avancé · **Durée estimée** : 6 à 8 h · **Environnement** : Cisco Packet Tracer 8.x

## Objectif de la phase

Industrialiser la configuration avec les outils natifs de l'IOS : inventaire et diagnostics, sauvegarde et rechargement, archivage et comparaison des configurations, modèles commentés, puis méthodologie de dépannage et documentation d'incident.

> Cette phase remplace les volets Linux/automatisation du plan initial par leurs **équivalents Cisco IOS**, afin de respecter le périmètre Packet Tracer uniquement.

## Chapitres

| N° | Chapitre | Prérequis |
|---|---|---|
| 25 | [Administration IOS avancée](../chapitres/chapitre-25/README.md) | Phase 4 |
| 26 | [Modèles de configuration, archivage et cohérence](../chapitres/chapitre-26/README.md) | Chapitre 25 |
| 27 | [Méthodologie de dépannage et documentation réseau](../chapitres/chapitre-27/README.md) | Chapitre 26 |

## Compétences acquises

- identifier un équipement et ses modules avec `show version` et `show inventory` ;
- observer CPU, mémoire, voisins CDP/LLDP et compteurs d'erreurs ;
- sauvegarder, comparer et restaurer une configuration avec `archive` ;
- appliquer des modèles de configuration cohérents et des conventions de nommage ;
- conduire un diagnostic en six étapes et rédiger un rapport d'incident.

## Projet de phase

**Exploiter une infrastructure documentée et cohérente.** À partir d'une topologie fournie, auditer les configurations, corriger les écarts au modèle, provoquer une panne puis documenter le diagnostic et la remédiation. Les règles sont dans [CONVENTIONS.md](../CONVENTIONS.md).

## Livrables attendus

1. Inventaire des équipements (modèle, version IOS, adresses de management).
2. Modèle de configuration commenté pour un routeur et un switch.
3. Diff avant/après correction via `show archive config differences`.
4. Rapport d'incident structuré : symptôme, cause, commandes, correction, prévention.

---

[← Phase 4 — Services et sécurité](phase-04.md) · [Phase 6 — Projets de synthèse →](phase-06.md)
