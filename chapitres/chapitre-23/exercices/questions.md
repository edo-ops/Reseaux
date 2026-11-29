# Exercices — Haute disponibilité HSRP et VRRP

Répondez par écrit avant de consulter [corrections.md](corrections.md). Aucune réponse n'est donnée dans ce fichier.

## Exercice 1 — Rôle de la passerelle virtuelle

Un PC a pour passerelle `192.168.10.254`, alors que les deux routeurs du VLAN ont les adresses `192.168.10.1` et `192.168.10.2`. Expliquez pourquoi le `ping` vers la passerelle réussit et quel mécanisme Ethernet permet la bascule sans changer la configuration du PC.

## Exercice 2 — Élection HSRP

Deux routeurs ont la priorité par défaut `100`. R1 a l'adresse `192.168.10.1`, R2 l'adresse `192.168.10.2`. Lequel devient `Active` et pourquoi ? Que faut-il ajouter pour que R1 soit actif de façon déterministe ?

## Exercice 3 — Preempt et track

R1 a la priorité `110`, R2 la priorité `100`, et `preempt` n'est configuré nulle part. R1 redémarre. Décrivez l'état des deux routeurs après le redémarrage. Que change l'ajout de `preempt` ? Que fait `standby 10 track GigabitEthernet0/1 30` si le lien WAN de R1 tombe ?

## Exercice 4 — Écriture des commandes

Écrivez les commandes IOS nécessaires pour, sur `GigabitEthernet0/0` de R1 :

1. activer HSRP version 2 ;
2. déclarer la VIP `192.168.20.254` dans le groupe `20` ;
3. fixer la priorité à `120` ;
4. autoriser la reprise du rôle actif ;
5. suivre l'interface `GigabitEthernet0/1` avec une pénalité de `40`.

## Exercice 5 — HSRP, VRRP ou GLBP ?

Un site doit être interopérable avec un routeur d'un autre constructeur. Un autre site souhaite répartir les postes entre deux routeurs actifs. Indiquez pour chaque cas le protocole adapté et justifiez en une phrase. Donnez ensuite la commande de vérification propre à VRRP.
