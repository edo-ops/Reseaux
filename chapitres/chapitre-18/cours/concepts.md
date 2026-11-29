# 18. Concepts — sécurité de base et accès distant SSH

## 18.1 Pourquoi durcir un routeur ?

Un routeur Cisco IOS répond par défaut à plusieurs services : Telnet sur les lignes VTY, CDP sur les interfaces, mot de passe de enable faiblement protégé. La sécurité de base consiste à réduire cette surface d'attaque avant toute mise en production dans Packet Tracer.

| Mesure | Commande clé | Effet |
|---|---|---|
| Mot de passe privilégié fort | `enable secret` | Remplace `enable password` par un hachage robuste |
| Chiffrement des mots de passe en clair | `service password-encryption` | Protège les mots de passe des lignes dans la configuration |
| Comptes locaux | `username admin secret` | Authentification individuelle sur les accès distants |
| Blocage après échecs | `login block-for` | Punissement temporaire après plusieurs mauvais mots de passe |
| Accès chiffré | SSH version 2 | Remplace Telnet, qui transmet les mots de passe en clair |

⚠️ `service password-encryption` n'est pas un chiffrement réversible sécurisé : il masque les mots de passe dans `show running-config`. Il ne remplace pas `enable secret`.

## 18.2 Différence Telnet / SSH

Telnet transporte la session en clair : tout observateur sur le chemin peut lire les mots de passe et les commandes. SSH chiffre la session et authentifie le serveur grâce à une paire de clés RSA générée sur le routeur.

| Propriété | Telnet | SSH v2 |
|---|---|---|
| Confidentialité | Aucune | Chiffrement symétrique négocié |
| Authentification du serveur | Aucune | Clé publique RSA |
| Utilisation recommandée | À désactiver | `transport input ssh` |
| Commande de vérification | `show users` | `show ip ssh`, `show users` |

## 18.3 Les lignes VTY

Les lignes VTY (`line vty 0 4`) représentent cinq connexions distantes simultanées. Leur configuration détermine qui peut se connecter et avec quel protocole.

| Commande | Rôle |
|---|---|
| `login local` | Utilise la base locale des `username` |
| `transport input ssh` | N'autorise que SSH sur ces lignes |
| `exec-timeout 5 0` | Déconnecte après 5 minutes d'inactivité |
| `access-class` | Limite les adresses sources autorisées (chapitre 17) |

⚠️ Si une ACL est appliquée aux lignes VTY, garder une session console ouverte pendant les tests : une erreur d'ACL peut rendre le routeur injoignable à distance.

## 18.4 Blocage des tentatives

`login block-for 120 attempts 3 within 60` signifie : après 3 échecs en 60 secondes, bloquer les nouvelles tentatives pendant 120 secondes. IOS journalise l'événement et met la période en quiet mode.

| Paramètre | Valeur de l'exemple | Signification |
|---|---|---|
| Durée de blocage | `120` secondes | Temps pendant lequel les connexions sont refusées |
| Nombre d'échecs | `3` | Seuil de déclenchement |
| Fenêtre d'observation | `60` secondes | Intervalle durant lequel les échecs sont comptés |

## 18.5 CDP et exposition d'informations

CDP (Cisco Discovery Protocol) annonce sur chaque port actif le nom de l'équipement, sa plateforme, sa version IOS et ses adresses. Sur un port accessible à des utilisateurs, ces informations facilitent la reconnaissance du réseau.

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# no cdp enable
```

⚠️ CDP est actif par défaut sur les interfaces Cisco. Désactiver CDP sur le port face à la PC ne supprime pas la connectivité : cela supprime seulement les annonces.

## 18.6 Supervision

- `show ip ssh` : version SSH activée, état du serveur, nombre d'authentifications réussies et échouées.
- `show users` : liste des sessions actives avec leur ligne, leur adresse source et leur durée.
- `show login failures` : détails des échecs récents.
- `show cdp neighbors detail` : informations reçues des voisins Cisco.

## 18.7 Récapitulatif

Un accès distant sûr combine mot de passe privilégié fort, comptes locaux, blocage des échecs, SSH v2 et désactivation de CDP sur les ports exposés. La vérification finale repose sur `show ip ssh` et `show users`.
