# Corrigés détaillés : OSPF multi-zones et redistribution

Retour aux [questions](questions.md).

## Exercice 1 — Architecture en zones

1. Non. Dans OSPF, toutes les zones non backbone doivent être connectées à l'area 0. Un lien direct entre l'area 10 et l'area 10 ne permet pas d'échanger des routes inter-zones : une zone non backbone ne propage pas les LSA inter-zones reçues d'une autre zone non backbone.
2. Le routeur reliant l'area 10 au backbone est un **ABR** : il possède au moins une interface dans l'area 0 et une interface dans l'area 10, maintient une LSDB par zone et génère des LSA de type 3.
3. Une **virtual link** (`area <id> virtual-link <router-id>`) peut raccorder logiquement une zone au backbone via une zone intermédiaire. Packet Tracer ne prend pas en charge les virtual links : dans le TP, R2 doit rester physiquement connecté aux deux zones.

## Exercice 2 — LSA et codes de route

1. L'ABR génère une **LSA de type 3 (Summary LSA)** pour annoncer le préfixe de l'area 10 dans l'area 0.
2. Sur R1, la route apparaît avec le code **`O IA`** (OSPF Inter-Area) et l'AD 110.
3. La statique redistribuée est annoncée par une **LSA de type 5 (External LSA)** générée par l'ASBR ; sur R3, elle apparaît en **`O E2`** avec une métrique externe de 20 par défaut.

## Exercice 3 — Récapitulation

1. Le préfixe commun est **192.168.30.0/23**, masque 255.255.255.0 étendu d'un bit — soit 255.255.254.0 — qui couvre 192.168.30.0 à 192.168.31.255.
2. Sur l'ABR, en mode `router ospf 1` : `area 10 range 192.168.30.0 255.255.254.0`.
3. Tant qu'au moins un sous-réseau couvert reste actif, le résumé reste annoncé et le changement est masqué pour l'area 0. Si les deux disparaissent, l'ABR retire la LSA récapitulative. ⚠️ Packet Tracer peut ne pas reproduire ce comportement.

## Exercice 4 — Redistribution

1. Non. Sans `subnets`, Cisco IOS ne redistribue que les routes classful. Or 172.16.99.0/24 est un sous-réseau de 172.16.0.0/16 (classe B) : il est ignoré. La commande correcte est `redistribute static subnets`.
2. La métrique externe par défaut est **20**, avec un type E2 : le coût n'augmente pas le long du chemin OSPF.
3. Ajouter `metric-type 1` : `redistribute static subnets metric-type 1`. Le coût total vu par les récepteurs devient la métrique externe additionnée du coût interne jusqu'à l'ASBR.

## Exercice 5 — Route par défaut

1. Aucune LSA type 5 pour 0.0.0.0/0 n'est émise : `default-information originate` exige une route par défaut valide dans la table de l'ASBR.
2. L'option `always` force l'émission même sans route par défaut locale. Le risque est d'annoncer une sortie inexistante : les autres routeurs envoient leur trafic vers un ASBR qui ne peut pas le transmettre (trou noir).
3. `show ip route` sur R3 affiche `O*E2 0.0.0.0/0` via 10.0.23.2 ; `show ip ospf database external` affiche la LSA externe pour 0.0.0.0/0 sur IOS réel.
