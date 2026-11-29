# Évaluation — Modèles de configuration, archivage et cohérence

## Questions (10 points)

1. Dans quel mode IOS configure-t-on `path` et `maximum` pour l'archive ?
2. Que déclenche le paramètre `write-memory` ?
3. Quelle commande force la création d'un snapshot sans attendre un événement ?
4. Quelle commande affiche la liste des versions archivées ?
5. Dans `show archive config differences`, que signifie une ligne préfixée par `-` ?
6. Quelle commande réalise une vraie restauration en supprimant les lignes ajoutées depuis la version cible ?
7. Pourquoi `copy flash:R1-1 running-config` n'est-il pas une restauration ?
8. Que permet `show running-config | section router ospf` ?
9. Quel paramètre de `log config` masque les secrets saisis en clair ?
10. Citez deux conventions de nommage vues dans ce chapitre.

## Corrigé

1. Mode `config-archive`, accessible par `archive` en configuration globale.
2. Un snapshot automatique à chaque `copy running-config startup-config`.
3. `archive config` en EXEC privilégié.
4. `show archive`.
5. La ligne existe dans la première version comparée mais pas dans la seconde : elle a été supprimée.
6. `configure replace flash:R1-1` (avec `force` pour éviter la confirmation).
7. C'est une fusion : les lignes absentes du fichier source restent dans `running-config`.
8. Afficher uniquement le bloc `router ospf` et ses sous-lignes.
9. `hidekeys`.
10. Par exemple `R1` pour un routeur de site 1, `SW1` pour un switch, `Loopback0` en /32 pour l'administration, description `LAN - vers SW1 g0/1`.

## Grille de notation sur 20

| Critère | Points |
|---|---|
| 10 questions ci-dessus | 10 |
| TP : archive et journal actifs, versions visibles | 3 |
| TP : différences correctement interprétées | 2 |
| TP : restauration et persistance vérifiées | 3 |
| TP : modèle commenté et conventions respectées | 2 |

⚠️ Une configuration TP où `copy running-config startup-config` n'a jamais été exécuté perd 2 points même si les snapshots existent.

## Scénario de dépannage (bonus)

Un collègue a modifié `R1`, puis il constate que le nouveau `hostname` est actif mais que l'ancien est revenu après `reload`. Il n'arrive pas à retrouver quelle commande a changé le nom.

**Questions :** expliquez le phénomène, donnez la commande qui aurait permis de le tracer et la procédure pour rendre le changement durable.

**Corrigé attendu :** la modification n'a été faite que dans `running-config` ; `reload` a rechargé `startup-config` inchangé. Le journal `log config` avec `logging enable` aurait conservé la commande `hostname` avec l'utilisateur et la session. Procédure :

```cisco
R1# show archive log config all
R1# show archive config differences flash:configs/R1-1 system:running-config
R1# copy running-config startup-config
R1# archive config
R1# show archive
```
