# Corrigés détaillés : OSPF mono-zone

Retour aux [questions](questions.md).

## Exercice 1 — État de lien et vecteur distance

1. RIP échange sa table de routage (réseaux et nombre de sauts) avec ses voisins. OSPF échange des **descriptions de liens** : chaque routeur annonce l'état de ses propres interfaces et de ses voisins, puis calcule localement les routes avec Dijkstra.
2. La LSA type 1, ou Router LSA, est générée par chaque routeur. Elle liste ses liens, les adresses et masques associés, le coût de chaque interface et l'identité des voisins.
3. Le calcul SPF doit reposer sur une vue identique de la topologie. Si un routeur possède une LSDB différente, son arbre de plus court chemin est faux et des boucles ou des trous noirs apparaissent. L'inondation des LSA garantit cette identité dans la zone.

## Exercice 2 — Router-id

1. Le router-id sera **9.9.9.9**, l'adresse de Loopback0.
2. L'ordre est : router-id explicitement configuré, puis adresse IP la plus haute d'une interface loopback active, puis adresse IP la plus haute d'une interface physique active. La loopback gagne ici malgré son adresse numériquement inférieure à certaines interfaces physiques.
3. Saisir `router ospf 1`, puis `router-id 1.1.1.1`. Le nouveau router-id n'est applicable qu'après `clear ip ospf process` (réponse `yes`) ou un redémarrage du routeur.

## Exercice 3 — DR et BDR

1. R2 (priorité 10) devient **DR** et R3 (priorité 5) devient **BDR**, quels que soient les ordres de démarrage relatifs dès lors que l'élection a lieu avec ces quatre routeurs présents.
2. R4, avec `ip ospf priority 0`, ne participe pas à l'élection : il reste **DROther** et établit une adjacency avec le DR et le BDR uniquement.
3. L'élection n'étant **pas préemptive**, R2 reste DR. R1 ne deviendra DR qu'après la panne du DR et du BDR, ou après un redémarrage du processus OSPF sur le segment.

## Exercice 4 — Coût OSPF

1. `coût = 10^8 / bande passante en bit/s`. FastEthernet : 100 000 000 / 100 000 000 = **1**. Série 64 kbit/s : 100 000 000 / 64 000 = **1562,5**, arrondi à **1562** dans IOS.
2. Le chemin par FastEthernet est préféré, car OSPF minimise la somme des coûts.
3. En mode configuration d'interface : `ip ospf cost 20`.

## Exercice 5 — Dépannage d'adjacence

1. Les causes probables sont un MTU différent entre les deux interfaces, des erreurs de numéros de séquence dans l'échange des DBD, ou une instabilité de la liaison. Un router-id dupliqué peut également bloquer l'échange.
2. `show ip ospf neighbor detail`, `show ip ospf interface`, `show interfaces` pour comparer le MTU, et `debug ip ospf adj` pour observer la négociation maître/esclave.
3. L'état **Full** : les deux LSDB sont synchronisées et l'adjacency est complète. L'état `2-Way` est normal uniquement entre deux DROthers.
