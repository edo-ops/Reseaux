# Exercices — Modèles de configuration, archivage et cohérence

## Exercice 1 — Paramètres d'archive

Un administrateur configure `path flash:configs/R4`, `maximum 10` et `write-memory`, mais `show archive` reste vide après plusieurs `copy running-config startup-config`. Donnez deux causes possibles et la commande manuelle qui force un snapshot.

## Exercice 2 — Lire une différence

La sortie de `show archive config differences flash:configs/R1-1 flash:configs/R1-2` contient :

```text
 interface GigabitEthernet0/0
 -description LAN - vers SW1 g0/1
 +description LAN - version 2
 +no ip redirects
```

Décrivez exactement ce qui a changé entre les deux versions et indiquez laquelle des deux contient `no ip redirects`.

## Exercice 3 — Restauration ou fusion

Vous devez revenir à la configuration `flash:configs/R1-1` après avoir ajouté une interface Loopback9. Comparez les effets de `configure replace flash:configs/R1-1 force` et de `copy flash:configs/R1-1 running-config`. Laquelle supprime Loopback9 ? Pourquoi ?

## Exercice 4 — Conventions et modèle

Proposez un extrait de modèle commenté pour le routeur `R7` de site 7 : loopback d'administration `10.255.0.7/32`, interface `g0/0` en `10.7.1.1/24` vers le switch `SW-A7`. Appliquez les conventions de nommage du chapitre et ajoutez un commentaire sur chaque valeur propre au site.

## Exercice 5 — Contrôle avant déploiement

Avant d'appliquer un modèle à R1, listez quatre commandes IOS de contrôle et expliquez ce que chacune apporte. Que faire si `show archive config differences` révèle une ligne `-` sur une ACL ?

⚠️ Les corrigés sont dans [corrections.md](corrections.md) ; le rappel des commandes dans [fonctionnement.md](../cours/fonctionnement.md).
