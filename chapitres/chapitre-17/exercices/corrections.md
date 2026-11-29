# 17. Corrigés détaillés

## Exercice 1 — Ordre et deny implicite

La connexion HTTP est refusée. Cisco IOS évalue la première ligne : `deny ip any any` correspond à tous les paquets IP, y compris HTTP. L'évaluation s'arrête immédiatement, la ligne `permit` n'est jamais atteinte.

⚠️ Le deny implicite n'est même pas nécessaire ici : le refus explicite en tête suffit à bloquer tout le trafic. Il faut placer les règles spécifiques avant les règles générales.

## Exercice 2 — Masques génériques

| Destination | Masque générique | Explication |
|---|---|---|
| `10.1.2.3` seul | `0.0.0.0` | Tous les bits doivent correspondre, équivalent `host` |
| `172.16.0.0/16` | `0.0.255.255` | Les deux premiers octets sont fixes |
| `192.168.5.128/25` | `0.0.0.127` | Le dernier bit du quatrième octet est fixé à `1` |
| Toutes les adresses | `255.255.255.255` | Tous les bits sont indifférents, équivalent `any` |

## Exercice 3 — Standard ou étendue ?

1. ACL **standard** numéro `10` ou `20`, placée au plus près de la destination : le critère est uniquement l'adresse source.

   ```cisco
   R(config)# access-list 10 deny host 192.168.10.50
   R(config)# access-list 10 permit any
   ```

2. ACL **étendue**, placée près de la source : les ports sont examinés.

   ```cisco
   R(config)# ip access-list extended HTTP-SEULEMENT
   R(config-ext-nacl)# permit tcp 192.168.10.0 0.0.0.255 any eq 80
   R(config-ext-nacl)# permit tcp 192.168.10.0 0.0.0.255 any eq 443
   ```

3. ACL **étendue** avec source et destination, placée près de la source `192.168.20.0/24` :

   ```cisco
   R(config)# ip access-list extended BLOQUE-SERVEUR
   R(config-ext-nacl)# deny ip 192.168.20.0 0.0.0.255 host 10.0.0.9
   R(config-ext-nacl)# permit ip any any
   ```

## Exercice 4 — Écriture d'une ACL nommée

```cisco
R1(config)# ip access-list extended LAN-POLICY
R1(config-ext-nacl)# 10 permit icmp 192.168.10.0 0.0.0.255 any
R1(config-ext-nacl)# 20 permit tcp 192.168.10.0 0.0.0.255 any eq 80
R1(config-ext-nacl)# 30 permit tcp 192.168.10.0 0.0.0.255 any eq 443
R1(config-ext-nacl)# 40 deny ip any any log
R1(config-ext-nacl)# exit
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group LAN-POLICY in
```

Les numéros de séquence permettent d'insérer une ligne entre deux autres avec `15 permit ...` ou de supprimer une ligne avec `no 20`.

## Exercice 5 — Anti-spoofing

En sens `in` sur le lien WAN, l'ACL examine les paquets **entrant** depuis l'extérieur : toute source `192.168.10.0/24` est détectée comme usurpée et rejetée avant tout routage.

En sens `out`, la règle filtrerait des paquets **sortant** vers le fournisseur. Or le trafic légitime du LAN sort précisément avec cette source : il serait supprimé. La règle deviendrait inutile contre l'usurpation et bloquerait l'accès Internet. Le sens `in` est donc le seul correct pour une protection d'entrée.
