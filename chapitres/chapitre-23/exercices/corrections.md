# Corrigés détaillés — Haute disponibilité HSRP et VRRP

## Exercice 1 — Rôle de la passerelle virtuelle

L'adresse `192.168.10.254` n'appartient à aucune interface physique : elle est portée collectivement par le groupe HSRP. Le routeur `Active` répond aux requêtes ARP pour cette adresse en annonçant une **MAC virtuelle**. Les postes envoient donc leurs trames à cette MAC, qui est associée au routeur actif.

Lors d'une panne, le routeur `Standby` devient `Active` et répond à son tour à l'ARP avec la même MAC virtuelle. Le PC conserve sa passerelle et son entrée de cache ARP : la bascule lui est transparente après une courte interruption.

## Exercice 2 — Élection HSRP

Avec des priorités égales (`100`), HSRP départage les routeurs par l'adresse IP physique la plus élevée : c'est donc **R2** (`192.168.10.2`) qui devient `Active`. Ce comportement n'est pas déterministe du point de vue de l'administrateur.

Pour que R1 soit actif, il faut lui donner une priorité supérieure, par exemple `standby 10 priority 110`, et ajouter `standby 10 preempt` s'il doit reprendre le rôle après un redémarrage. La vérification se fait avec `show standby brief`.

## Exercice 3 — Preempt et track

Après redémarrage de R1, c'est R2 qui reste `Active` : il a continué à émettre les messages `hello` et R1, en arrivant, accepte le rôle `Standby` malgré sa priorité plus élevée. Sans `preempt`, il n'y a pas de reprise automatique.

Avec `standby 10 preempt` sur R1, celui-ci reprend le rôle `Active` dès que son interface est de nouveau opérationnelle, après un court délai.

`standby 10 track GigabitEthernet0/1 30` retire 30 points à la priorité de R1 si `G0/1` tombe : la priorité passe de `110` à `80`, donc sous celle de R2 (`100`). R2 devient actif même si le LAN de R1 est toujours `up`. Le suivi permet de détecter une panne **en amont** du LAN.

## Exercice 4 — Écriture des commandes

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# standby version 2
R1(config-if)# standby 20 ip 192.168.20.254
R1(config-if)# standby 20 priority 120
R1(config-if)# standby 20 preempt
R1(config-if)# standby 20 track GigabitEthernet0/1 40
R1(config-if)# end
R1# show standby brief
```

Chaque commande `standby` est préfixée du numéro de groupe `20`, qui doit être identique sur tous les membres. La priorité `120` place R1 devant un voisin configuré à `100`, et `preempt` garantit la reprise après rétablissement.

## Exercice 5 — HSRP, VRRP ou GLBP

| Besoin | Protocole | Justification |
| --- | --- | --- |
| Interopérabilité multi-constructeurs | VRRP | Protocole ouvert défini par une RFC, contrairement à HSRP propriétaire Cisco |
| Répartition des postes entre deux routeurs | GLBP | L'AVG distribue des MAC virtuelles différentes aux clients pour équilibrer le trafic sortant |

Vérification VRRP : `show vrrp` (vue détaillée avec les rôles `Master` / `Backup`) ou `show vrrp brief` (vue synthétique).

⚠️ GLBP équilibre uniquement le trafic **sortant** des postes ; le trafic retour dépend de la table de routage. Il ne remplace pas une étude de routage ni une politique QoS.
