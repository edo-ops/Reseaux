# Conventions de nommage et de documentation

Ces règles garantissent un dépôt homogène, facile à parcourir et vérifiable. Elles s'appliquent à tous les chapitres, labs et projets.

## 1. Arborescence et noms de fichiers

- Un chapitre = un dossier `chapitres/chapitre-XX/`, où `XX` est le numéro sur deux chiffres (`01` à `30`).
- Les noms de fichiers sont en minuscules avec tirets : `concepts.md`, `fonctionnement.md`, `addressing.md`.
- Le fichier d'entrée d'un dossier s'appelle toujours `README.md` (majuscules).
- Un lab = `labs/TP-XX/`, numéroté à partir de `TP-01`.
- Un projet = `projets/projet-XX-nom-court/README.md`.

```text
chapitres/chapitre-XX/
├── README.md
├── cours/{concepts.md,fonctionnement.md,schemas/diagrammes.md}
├── labs/TP-01/{README.md,topology.md,addressing.md,configurations/running-config.txt}
├── exercices/{questions.md,corrections.md}
├── evaluation/evaluation.md
└── ressources/references.md
```

## 2. Nommage des équipements et des adresses

| Élément | Convention | Exemple |
|---|---|---|
| Routeur | `R` + numéro | `R1`, `R2`, `ISP` |
| Switch | `SW` + numéro | `SW1`, `SW2` |
| Poste | `PC-` + numéro ou rôle | `PC-1`, `PC-user` |
| Serveur | `SRV` + numéro ou rôle | `SRV1`, `SRV-DNS` |
| Interface | forme courte IOS | `g0/0`, `f0/1`, `g0/0.10` |
| LAN | `/24`, passerelle en `.1` | `192.168.10.0/24`, `.1` |
| Lien point à point | `/30` | `10.0.12.0/30` |
| Tunnel GRE | `/30` dédié | `10.9.0.0/30` |
| VLAN de management | VLAN 99 | `192.168.99.0/24` |

Toute topologie est accompagnée d'un tableau d'adressage : équipement, interface, IPv4, masque, passerelle, VLAN.

## 3. Rédaction

- Tout le contenu est en **français**, avec des phrases courtes et un style pratique.
- Les titres de section suivent la numérotation du chapitre : `## 12.3 Routes par défaut`.
- Les avertissements utilisent `> ⚠️` et précisent le risque et la précaution.
- Les listes à puces décrivent des actions ou des critères, jamais des paragraphes longs.
- Dans un tableau, un pipe littéral est échappé : `\|` (par exemple `show running-config \| section interface`).
- Un exercice n'est jamais suivi immédiatement de sa réponse : les corrigés sont dans `exercices/corrections.md`.

## 4. Blocs de code Cisco IOS

- Langage du bloc : ` ```cisco `.
- Conserver les invites exactes : `Router>`, `Router#`, `Router(config)#`, `Router(config-if)#`, `SW1(config)#`.
- Les commentaires de configuration commencent par `!`.
- Ne pas coller de sortie de commande dans un bloc de configuration : placer les résultats attendus dans un tableau ou une liste.
- Commandes de vérification privilégiées : `show ip interface brief`, `show ip route`, `show vlan brief`, `show interfaces trunk`, `show access-lists`, `show ip nat translations`, `show ip ospf neighbor`, `show standby brief`.

## 5. Schémas

- Les schémas sont écrits en **Mermaid** dans `cours/schemas/diagrammes.md` et `labs/TP-01/topology.md`, avec des blocs ` ```mermaid `.
- Chaque schéma a une légende : ce qu'il représente et ce qu'il faut observer.
- Les nœuds portent des noms courts (`R1`, `SW1`, `VLAN 10`) et des libellés lisibles.
- Quelques topologies clés disposent en plus d'un `topology.png` ; le Markdown reste la source de vérité.

## 6. Liens

- **Uniquement des liens relatifs** : aucun chemin absolu, aucun `http://` interne au dépôt.
- Pour éviter les problèmes de rendu, ne pas utiliser d'ancres internes accentuées : un lien pointe vers un fichier `.md`, pas vers `#partie-...`.
- Depuis un chapitre, un chapitre voisin s'écrit `../chapitre-YY/README.md`, le sommaire général `../../README.md`.
- Depuis un lab, la configuration s'écrit `configurations/running-config.txt`.
- Tout lien doit être vérifié avant publication.

## 7. Checklist avant publication

1. `python3 outils/verifier-liens.py` : aucun lien, ancre ou pipe de tableau invalide.
2. Tous les chapitres 01 à 30 contiennent les douze fichiers attendus.
3. Navigation haut/bas cohérente et sommaire général à jour.
4. Aucune référence à un environnement hors Packet Tracer/IOS.
5. Configurations IOS testables dans Packet Tracer 8.x.
6. `git status` propre, commit signé d'un message français, push sur Gitea et GitHub.

## 8. Niveaux

| Niveau | Définition |
|---|---|
| Débutant | Aucun prérequis ; découverte et configurations simples. |
| Intermédiaire | Concepts de routage/commutation déjà vus ; topologies à 3 équipements. |
| Avancé | Sécurité, redondance et services combinés. |
| Expert | Projet autonome avec choix d'architecture et audit. |

---

[← Sommaire général](README.md)
