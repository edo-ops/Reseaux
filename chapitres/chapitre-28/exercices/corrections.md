# 28. Corrigés détaillés des exercices de conception

## Exercice 1 — Extension de l'entreprise

1. **Choix cohérent :** VLAN 30, réseau `192.168.30.0/24`, passerelle `192.168.30.1`. La numérotation suit celle des VLAN 10 et 20, le troisième octet reste aligné sur l'identifiant de VLAN : la lecture du plan d'adressage reste immédiate.
2. **Sur SW1 :** `vlan 30`, `name Compta`, configuration du port en `switchport access vlan 30` et `switchport mode access`, puis `switchport trunk allowed vlan 10,20,30` sur `Gi0/1`. Si l'ancienne commande `allowed vlan 10,20` est conservée, les trames VLAN 30 ne franchissent jamais le trunk : c'est l'erreur la plus fréquente.
3. **Sur R1 :** sous-interface `Gi0/0.30` avec `encapsulation dot1Q 30` et `ip address 192.168.30.1 255.255.255.0`, `ip nat inside`, exclusion `.1` à `.99`, pool `VLAN30` avec `default-router 192.168.30.1` et `dns-server 192.168.10.53`, réseau `192.168.30.0 0.0.0.255 area 0` en `passive-interface`, et ajout de `access-list 1 permit 192.168.30.0 0.0.0.255`. Sans cette dernière ligne, le nouveau VLAN peut dialoguer en local mais ne sort pas vers Internet.
4. **Tests :** depuis un poste comptable, `ping 192.168.10.80` doit réussir (inter-VLAN et ACL 101 inchangée) ; depuis le même poste, le client HTTP vers `http://203.0.113.1` doit réussir avec une entrée PAT source `192.168.30.100` dans `show ip nat translations`.

## Exercice 2 — Règle de filtrage évoluée

```cisco
access-list 101 deny tcp 192.168.20.0 0.0.0.255 host 192.168.10.80 eq 22
access-list 101 permit tcp host 192.168.10.50 host 192.168.10.80 eq 22
access-list 101 deny tcp any host 192.168.10.80 eq 22
access-list 101 permit tcp 192.168.10.0 0.0.0.255 host 192.168.10.80 eq 80
access-list 101 permit ip any any
```

L'ACL est appliquée en sortie sur `Gi0/0.20` seulement si l'on veut filtrer les invités : pour filtrer aussi l'administration VLAN 10, il faut une seconde ACL appliquée sur `Gi0/0.10` en entrée ou en sortie sur le serveur côté switch (non filtrable sur un 2960 sans ACL matérielle dédiée). La correction attendue privilégie une ACL 101 étendue appliquée en entrée sur `Gi0/0.10` **et** une ACL 102 sur `Gi0/0.20`, chaque ACL se terminant par `permit ip any any`.

L'ordre est déterminant car IOS évalue les lignes séquentiellement et s'arrête à la première correspondance (priorité à la première correspondance). Une `permit ip any any` en tête autoriserait tout, y compris SSH depuis le VLAN 20 : les lignes suivantes ne seraient jamais évaluées. Le `deny` implicite final n'est jamais atteint ici grâce au `permit ip any any` final.

Vérification : `show access-lists 101` affiche les compteurs `matches` ; après un test SSH réussi depuis `.50` et un test refusé depuis `.51`, seules les lignes correspondantes doivent s'incrémenter.

## Exercice 3 — Panne DHCP

1. Causes possibles : (a) couche 2, le port `Fa0/2` est dans le mauvais VLAN ou le trunk n'autorise pas le VLAN 20 ; (b) couche 3, la sous-interface `Gi0/0.20` est `down/down`, absente ou mal adressée ; (c) service, le pool `VLAN20` n'existe pas, sa plage est épuisée ou les PC ont une réservation statique erronée.
2. Commandes : `show vlan brief` et `show interfaces trunk` pour (a) ; `show ip interface brief` et `show ip interface GigabitEthernet0/0.20` pour (b) ; `show ip dhcp pool VLAN20` et `show ip dhcp binding` pour (c).
3. Séquence rapide : d'abord `show ip dhcp binding` (révèle immédiatement si le pool répond), puis `show ip interface brief` (état de la passerelle), puis `show vlan brief` et `show interfaces trunk`. On ne modifie qu'une seule cause à la fois avant de relancer le DHCP sur le PC (`ipconfig /renew` dans l'invite PT).

⚠️ Une adresse `169.254.x.x` signale un échec d'obtention DHCP (APIPA) : le PC n'a pas reçu d'offre, donc le problème se situe avant l'étape ACK, rarement dans le DNS.

## Exercice 4 — NAT et OSPF

Si R-ISP apprend `192.168.10.0/24` et `192.168.20.0/24` par OSPF, il répond aux paquets dont la source est l'adresse privée réelle : le routeur d'entreprise n'a pas besoin de traduire car la destination est « dans la table de routage ». Le trafic circule en privé sur le lien WAN, ce qui est à la fois une fuite d'adressage RFC 1918 et une panne de PAT.

Corrections : (1) ne jamais annoncer les LAN dans le `router ospf` du routeur d'entreprise ; les garder en `passive-interface` avec `network` locale est toléré ici parce que R-ISP n'est pas voisin sur ces segments, mais l'annonce doit être filtrée ou supprimée sur R-ISP ; (2) sur R-ISP, retirer les `network 192.168.x.0` et conserver uniquement `10.0.0.0/30` et `203.0.113.1/32`, ou appliquer un `distribute-list` en entrée refusant les préfixes `192.168.0.0/16`.

`show ip route` sur R-ISP ne doit plus contenir de route `O 192.168.x.0/24` ; `show ip nat translations` sur R1 doit afficher la correspondance `192.168.10.100:xxxx → 10.0.0.1:yyyy → 203.0.113.1:80`.

## Exercice 5 — Documentation et recette

Les cinq documents : schéma de topologie, plan d'adressage, configurations commentées, tableau de recette, rapport de synthèse avec limites et améliorations.

Exemple de ligne : `T6 | PC2 | HTTP http://192.168.10.80 | Échec + compteur ACL 101 incrémenté | OK — 2 matches après 2 essais`.

Un test fonctionnel vérifie qu'une action technique produit un effet (`ping` répond, DHCP fournit une adresse). Un test d'acceptation vérifie que l'exigence métier est respectée dans son contexte, y compris les cas interdits (le VLAN 20 ne doit **pas** accéder au site) et la traçabilité de la preuve. Un test d'acceptation est signé par une sortie `show` datée, pas seulement par un sentiment de « ça marche ».
