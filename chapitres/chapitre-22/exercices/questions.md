# Exercices — QoS avec MQC

Répondez par écrit avant de consulter [corrections.md](corrections.md). Aucune réponse n'est donnée dans ce fichier.

## Exercice 1 — Valeurs DSCP

Indiquez la valeur décimale et le rôle des marquages suivants : `CS0`, `EF`, `AF11`, `AF32`. Pourquoi `EF` est-il réservé à la voix plutôt qu'à un transfert de fichier ?

## Exercice 2 — Class-map

Un administrateur écrit :

```cisco
class-map match-all TEST
 match dscp ef
 match access-group 20
```

Expliquez quels paquets sont sélectionnés. Que changerait `match-any` ? Donnez la commande de vérification permettant de confirmer le type de la classe.

## Exercice 3 — Politique et interface

Écrivez la configuration IOS complète qui :

1. crée une classe `CM_AF` correspondant à `dscp af11` ;
2. crée une politique `PM_WAN` garantissant 30 % de bande à cette classe et limitant le trafic à 2 Mbit/s avec `police` en `drop` ;
3. applique la politique en sortie de `GigabitEthernet0/1`.

## Exercice 4 — Police ou shape

Une entreprise dispose d'un lien contractuel à 2 Mbit/s alors que l'interface routeur est à 100 Mbit/s. Les vidéoconférences subissent des pertes. Faut-il utiliser `police` ou `shape` ? Justifiez en deux phrases, puis donnez la commande correspondante avec un plafond de 2 000 000 bit/s.

## Exercice 5 — Dépannage MQC

Sur R1, la commande `show policy-map interface GigabitEthernet0/1` affiche une politique correcte mais tous les compteurs de `CM_VOIX_EF` restent à zéro, alors que les utilisateurs se plaignent de la qualité vocale. Proposez trois causes possibles et la commande IOS associée pour chaque cause.
