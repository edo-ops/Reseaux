# 30. Exercices de conception — projet final autonome

Ces exercices sont des mini-cahiers des charges. Aucune réponse n'est fournie ici ; les [attendus d'audit](corrections.md) donnent des invariants et des critères, pas une procédure de configuration.

## Exercice 1 — Matrice des flux

Le SI compte quatre VLAN (10, 20, 30, 40), deux routeurs d'entreprise et un routeur ISP. Pour chaque ligne ci-dessous, indiquez la décision (autoriser / refuser), l'équipement qui applique la règle et la commande `show` qui prouve le résultat.

1. VLAN 10 → serveur HTTP DMZ, TCP/80.
2. VLAN 10 → poste administration VLAN 20, tout protocole.
3. VLAN 20 → SSH du routeur du siège.
4. VLAN 40 → serveur DNS DMZ, UDP/53.
5. VLAN 30 → Internet simulé, tout protocole.

## Exercice 2 — Conception d'un plan d'adressage

Sans consulter le plan fourni, concevez un plan pour : trois VLAN au siège, un VLAN en agence, deux liens WAN `/30`, deux loopbacks `/32` pour les routeurs d'entreprise, une loopback NTP `/32`, un réseau tunnel `/30` et une adresse Internet simulée `/32`.

1. Justifiez le choix d'un même troisième octet que l'identifiant de VLAN.
2. Placez les serveurs, les passerelles et les plages DHCP sans conflit.
3. Listez trois erreurs qu'une relecture du plan doit détecter avant le déploiement.

## Exercice 3 — Routage et tunnel

Un étudiant annonce `192.168.10.0/24` et `192.168.40.0/24` dans OSPF sur les deux routeurs d'entreprise. Le tunnel est `up/up`, mais `show crypto ipsec sa` reste à zéro et `show ip nat translations` affiche une traduction pour le trafic inter-sites.

1. Expliquez la chaîne de causes.
2. Indiquez quelles routes `show ip route` doit afficher après correction.
3. Donnez une méthode d'audit qui prouve que le trafic inter-sites emprunte bien le tunnel.

## Exercice 4 — Audit de sécurité

Un collègue affirme : « L'ACL bloque le VLAN 20, donc le réseau est sûr. » Vous disposez des sorties `show access-lists`, `show running-config` et `show ip interface brief`.

1. Citez trois vérifications qui infirment ou confirment cette affirmation.
2. Expliquez la différence entre une règle configurée et une règle appliquée.
3. Proposez deux recommandations pour renforcer le plan de sécurité sans ajouter d'équipement.

## Exercice 5 — Plan de recette et rapport

Vous devez livrer un rapport d'audit en cinq pages maximum.

1. Proposez le plan (titres des sections) et expliquez pourquoi le rapport doit contenir un test négatif.
2. Pour le test « VLAN 10 ne peut pas joindre VLAN 20 », précisez la source, la commande, l'attendu et la preuve à joindre.
3. Rédigez trois recommandations classées par gravité, avec l'impact métier associé.
