# Exercices : RIP et EIGRP

Répondez par écrit avant de consulter les [corrigés](corrections.md). Aucune réponse n'est donnée dans ce document.

## Exercice 1 — Vecteur distance

R1 est connecté à R2 par une liaison série. R2 annonce à R1 le réseau 192.168.30.0/24 avec une distance de 1. R1 reçoit d'un autre voisin R4 une annonce du même réseau avec une distance de 3.

1. Quelle métrique R1 inscrira-t-il pour ce réseau ?
2. Sur quelle interface R1 transmettra-t-il les paquets ?
3. Que se passe-t-il si R2 annonce soudainement une distance de 5 ?

## Exercice 2 — Timers RIP

Un routeur RIP reçoit une mise à jour pour une route à 18 h 00.

1. À quelle heure la route sera-t-elle déclarée invalide ?
2. À quelle heure sera-t-elle supprimée de la table ?
3. Quel rôle joue le timer holddown dans cet intervalle ?

## Exercice 3 — Auto-summary

Un administrateur configure `router rip`, `version 2` mais oublie `no auto-summary`. Le routeur possède les interfaces 10.0.12.1/30 et 192.168.10.1/24.

1. Quel réseau sera annoncé pour l'interface série ?
2. Quel effet cela a-t-il sur la table de routage des voisins ?
3. Quelle commande corrige le problème ?

## Exercice 4 — EIGRP DUAL

Un routeur EIGRP a une FD de 281600 vers 192.168.30.0/24 via R2. Un voisin R3 annonce une distance annoncée de 128256 pour ce même réseau, avec une distance calculée locale de 307200.

1. R3 est-il un feasible successor ? Justifiez avec la condition de faisabilité.
2. Que se passe-t-il si le lien vers R2 tombe ?
3. Quelle commande permet de vérifier l'état « P » et la FD ?

## Exercice 5 — Choix de route et AD

Sur un routeur, le réseau 192.168.30.0/24 est connu par une route statique (AD 1), une route RIP (AD 120) et une route EIGRP interne (AD 90).

1. Quelle route sera installée dans la table de routage ?
2. Que faut-il faire pour que la route RIP soit utilisée ?
3. Quelle commande affiche l'AD et la métrique de la route retenue ?
