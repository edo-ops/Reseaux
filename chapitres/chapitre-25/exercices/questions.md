# Exercices — Administration IOS avancée

## Exercice 1 — Modes et invites

Un collègue tape `show ip interface brief` et obtient le message `% Invalid input detected at '^' marker`. Expliquez la cause probable et donnez la séquence exacte de commandes pour exécuter cette vérification. Précisez quel invite doit apparaître avant la commande.

## Exercice 2 — Aide et filtres

Vous devez vérifier uniquement le bloc `router ospf 1` d'une configuration de 400 lignes, puis compter les interfaces qui portent une adresse IP. Écrivez les deux commandes IOS correspondantes. Expliquez pourquoi `show running-config | begin router ospf` n'est pas idéal pour la première vérification.

## Exercice 3 — Interprétation d'un `show processes cpu`

La sortie affiche : `CPU utilization for five seconds: 92%/85%; one minute: 88%; five minutes: 84%`. Interprétez ces trois valeurs. Que signifie la seconde valeur après le pourcentage de cinq secondes ? Proposez deux causes possibles et deux commandes pour affiner le diagnostic.

## Exercice 4 — Voisinage et câblage

`show cdp neighbors` sur R1 affiche un voisin `SW2` sur `GigabitEthernet0/0`, alors que le plan de câblage annonce `SW1` sur ce port. Donnez trois explications possibles, dont une liée à la configuration et une liée à la documentation. Indiquez la commande permettant d'obtenir l'adresse IP annoncée par le voisin.

## Exercice 5 — Sauvegarde et rechargement

Un ingénieur modifie la configuration de R1 en distance, puis lance `reload` sans avoir sauvegardé. Décrivez ce qui se produit au redémarrage. Proposez une procédure utilisant `reload in 10` qui permet de récupérer automatiquement si la nouvelle configuration coupe l'accès VTY, et donnez la commande d'annulation une fois la modification validée.

⚠️ Ne pas consulter [corrections.md](corrections.md) avant d'avoir rédigé vos réponses. Le support de cours se trouve dans [concepts.md](../cours/concepts.md) et [fonctionnement.md](../cours/fonctionnement.md).
