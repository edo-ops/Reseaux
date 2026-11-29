# 18. Exercices — sécurité de base et SSH

## Exercice 1 — Mots de passe

Un administrateur a saisi `enable password cisco` et `service password-encryption`. Expliquer pourquoi cette configuration reste faible et proposer la commande de remplacement.

## Exercice 2 — Comptes et lignes VTY

Écrire les commandes qui créent le compte `admin` avec un secret, imposent l'authentification locale sur `line vty 0 4` et n'autorisent que SSH.

## Exercice 3 — Génération des clés

Un routeur porte le nom `R3` et le domaine `reseau.local`. Donner la commande de génération d'une clé RSA de 1024 bits, puis la commande qui limite le service SSH à la version 2. Que se passe-t-il si aucune clé n'existe ?

## Exercice 4 — Blocage des échecs

Interpréter la commande `login block-for 180 attempts 5 within 45`. Que se passe-t-il après le cinquième échec ? Quelle commande permet de consulter les échecs récents ?

## Exercice 5 — CDP et vérification

Le port relié à la PC d'administration annonce le nom et le modèle du routeur. Donner la commande qui supprime ces annonces sur ce port, puis deux commandes `show` permettant de vérifier le service SSH et les utilisateurs connectés.
