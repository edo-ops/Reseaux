# 28. Exercices de conception — sans corrigé

Répondez sur une feuille ou dans un document séparé. Aucune réponse n'est donnée ici : les corrigés détaillés se trouvent dans [corrections.md](corrections.md).

## Exercice 1 — Extension de l'entreprise

La direction ouvre un service comptabilité de 12 postes. Ces postes doivent être isolés des utilisateurs et des invités, mais doivent atteindre le serveur HTTP interne et sortir vers Internet.

1. Proposez un identifiant de VLAN et un réseau `/24` cohérent avec le plan existant.
2. Indiquez les modifications sur `SW1` (VLAN, port d'accès, trunk autorisé).
3. Indiquez les modifications sur `R1` (sous-interface, DHCP, OSPF, ACL de NAT).
4. Donnez deux tests d'acceptation supplémentaires.

## Exercice 2 — Règle de filtrage évoluée

Le serveur interne doit rester accessible en HTTP depuis le VLAN 10, mais l'administration du serveur (TCP/22) ne doit être possible que depuis `192.168.10.50`. Le VLAN 20 doit rester totalement interdit sur ce serveur.

1. Rédigez l'ACL étendue numérotée qui applique ces trois règles dans le bon ordre.
2. Précisez l'interface et le sens d'application.
3. Expliquez pourquoi l'ordre des lignes est déterminant et ce qui se passe si `permit ip any any` est placé en première ligne.

## Exercice 3 — Panne DHCP

Les PC du VLAN 20 obtiennent bien une adresse `169.254.x.x`. Le VLAN 10 fonctionne normalement. Le trunk est actif et `show ip interface brief` affiche `Gi0/0.20 up/up`.

1. Citez trois causes possibles, une par couche (2, 3, service).
2. Donnez la commande `show` qui permet d'éliminer ou de confirmer chaque cause.
3. Décrivez la séquence de diagnostic la plus rapide, du plus probable au moins probable.

## Exercice 4 — NAT et OSPF

Un stagiaire annonce les deux LAN dans OSPF chez `R-ISP` puis constate que les traductions PAT n'apparaissent plus pour les flux allant vers `203.0.113.1`.

1. Expliquez le chemin choisi par les paquets et pourquoi la traduction n'a pas lieu.
2. Proposez deux corrections : une sur le plan d'adressage, une sur la configuration OSPF.
3. Indiquez comment `show ip route` et `show ip nat translations` confirment la correction.

## Exercice 5 — Documentation et recette

Un collègue reçoit le `.pkt` sans documentation. Il ne peut pas répondre à la question « pourquoi le VLAN 20 ne peut-il pas accéder au site interne ? ».

1. Listez les cinq documents qui doivent accompagner le projet.
2. Rédigez une ligne de tableau de recette complète (ID, source, action, attendu, observé) pour ce comportement.
3. Formulez en deux phrases la différence entre un test fonctionnel et un test d'acceptation.
