# 29. Corrigés détaillés des exercices de conception

## Exercice 1 — Réglage HSRP

1. Au moment où `Gi0/1` tombe, le tracking retire 30 points : la priorité de R-A1 passe à 80, donc inférieure à celle de R-A2 (100). R-A2 devient active, envoie un ARP gratuit pour `192.168.10.254` et répond aux PC. Au retour du lien, R-A1 reprend 110 et, grâce à `preempt`, redevient active après le délai de preempt (immédiat par défaut).
2. Sans `preempt` sur R-A1, celui-ci reste standby même avec une priorité supérieure : il faudrait un nouveau basculement (perte de R-A2) pour qu'il reprenne le rôle. C'est parfois souhaitable pour éviter un battement (`flapping`) sur un lien instable.
3. Avec un tracking de 5, la priorité de R-A1 tombe à 105, toujours supérieure à 100 : aucune bascule n'a lieu et les postes envoient leur trafic à un routeur dont le WAN est down. La règle est : malus > (priorité actuelle − priorité standby), soit ici > 10.
4. Les valeurs par défaut `hello 3` / `hold 10` donnent une détection en environ 10 secondes. Pour un objectif strict inférieur à 10 s, configurer `standby 10 timers 1 3` (détection en ~3 s) sur les deux routeurs, valeurs identiques obligatoires.

## Exercice 2 — Annonces OSPF et chemin des données

1. Le trafic suit le chemin clair `R-A1 → R-ISP → R-B1`, car OSPF fournit une route plus courte (coût métriqueWAN faible) que la route statique via Tunnel0 ; la route statique n'est installée que si aucune route OSPF plus spécifique n'existe, or les deux préfixes sont `/24`.
2. Le trafic n'empruntant pas le tunnel, la liste d'intérêt `permit gre ...` ne correspond à aucun paquet : aucune SA IPsec ne se monte et les compteurs `encaps`/`decaps` restent à zéro. Le flux circule en clair sur le lien vers R-ISP.
3. Méthodes : (a) retirer les `network` LAN des processus OSPF et conserver les routes statiques via tunnel ; (b) garder les annonces OSPF mais filtrer avec un `distribute-list` en entrée sur R-ISP et sur les routeurs d'entreprise pour refuser `192.168.10.0/24` et `192.168.20.0/24` ; (c) augmenter le coût OSPF des liens WAN au-delà du coût du tunnel (solution fragile, déconseillée). La méthode (a) est la plus sûre et la plus lisible.

## Exercice 3 — NAT et exemption

1. La route-map ne comporte pas la séquence `deny 10` correspondant au flux inter-sites, ou son ACL `111` ne correspond pas aux bons réseaux source et destination, ou encore l'ACL contient `permit ip any any`. Toute correspondance avec une séquence `permit` déclenche le PAT.
2. La bonne ACL est `access-list 111 permit ip 192.168.10.0 0.0.0.255 192.168.20.0 0.0.0.255` et la séquence est `route-map NAT-EXEMPT deny 10` avec `match address 111`. Dans une route-map NAT, `deny` signifie « exclure de la traduction », ce qui est contre-intuitif mais obligatoire.
3. `show ip nat translations` ne doit afficher aucune entrée avec `192.168.10.10` comme adresse inside locale pour la destination `192.168.20.10` ; `show crypto ipsec sa` doit montrer des `encaps` et `decaps` croissants entre `10.0.0.1` et `10.0.0.3`, et `show ip route` sur R-A1 doit présenter `S 192.168.20.0/24 [1/0] via 192.168.100.2`.

## Exercice 4 — Expansion multisite

1. WAN : `172.16.4.0/30` entre R-C1 (`.1`) et R-ISP (`.3` sur `Gi0/3`). Loopback `10.0.0.4/32`. TunnelA-C : `192.168.100.8/30` (`.9` A1, `.10` C1) ; tunnelB-C : `192.168.100.12/30` (`.13` B1, `.14` C1). Routes : sur C1, `ip route 192.168.10.0/24 192.168.100.9` et `ip route 192.168.20.0/24 192.168.100.13` ; sur A1, `ip route 192.168.30.0/24 192.168.100.10` ; sur B1, `ip route 192.168.30.0/24 192.168.100.14`.
2. Une topologie en étoile complète (chaque site a un tunnel vers les deux autres) est la plus prévisible : le trafic A-B ne dépend pas de la disponibilité du site C. Une étoile centrale (A seul hub) économise des tunnels mais fait de A un point de défaillance unique et ajoute un saut inutile entre B et C. Le cahier des charges de redondance impose l'étoile complète.
3. Sur chaque routeur : une clé `crypto isakmp key CISCO123 address <loopback du nouveau peer>`, une entrée `crypto map CMAP-<site> <numéro> ipsec-isakmp` avec `set peer`, `set transform-set`, `match address`, une ACL `permit gre host <loopback local> host <loopback pair>` et une ACL d'exemption NAT `permit ip <LAN local> <LAN distant>`. Sur R-A1 et R-B1, ajouter un tunnel supplémentaire vers `10.0.0.4` ; sur R-C1, créer deux tunnels et deux crypto maps (une par peer).

## Exercice 5 — Supervision et sécurité

1. Causes : (a) le service syslog n'est pas activé sur le serveur PT ; (b) `logging host` absent ou adresse erronée sur R-A1 ; (c) une ACL VTY ou une ACL d'interface bloque UDP/514 ; (d) l'horloge de R-A1 n'est pas synchronisée, les messages arrivent mais sont datés de 1993 et paraissent « perdus ».
2. Contrôles : onglet `Services` du serveur PT (syslog actif, log view) ; `show running-config | include logging` ; `show access-lists` et `show ip interface` pour vérifier le sens d'application ; `show ntp status` et `show ntp associations`.
3. NTP donne une horloge commune : sans elle, les logs des quatre routeurs ne peuvent pas être classés chronologiquement, et la corrélation entre la panne de `Gi0/1`, la bascule HSRP et l'ouverture de la SA IPsec est impossible. `ntp master 3` sur R-ISP et `ntp server 10.0.0.9` sur les autres routeurs garantissent cette corrélation.
