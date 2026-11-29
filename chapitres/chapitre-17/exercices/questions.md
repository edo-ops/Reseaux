# 17. Exercices — ACL standards et étendues

## Exercice 1 — Ordre et deny implicite

Une ACL contient, dans cet ordre : `deny ip any any`, puis `permit tcp host 192.168.10.10 any eq 80`. Un client `192.168.10.10` tente une connexion HTTP. Que se passe-t-il ? Justifier.

## Exercice 2 — Masques génériques

Donner le masque générique correspondant à chacune des destinations :

1. l'hôte `10.1.2.3` uniquement ;
2. le réseau `172.16.0.0/16` ;
3. le réseau `192.168.5.128/25` ;
4. toutes les adresses.

## Exercice 3 — Standard ou étendue ?

Pour chaque besoin, indiquer le type d'ACL et l'emplacement conseillé :

1. interdire l'accès à tout le réseau à la machine `192.168.10.50` ;
2. autoriser uniquement HTTP et HTTPS depuis le LAN vers Internet ;
3. refuser l'accès à un serveur `10.0.0.9` depuis le réseau `192.168.20.0/24`.

## Exercice 4 — Écriture d'une ACL nommée

Écrire une ACL étendue nommée `LAN-POLICY` qui autorise ICMP, HTTP et HTTPS depuis `192.168.10.0/24` vers toute destination, journalise les refus, puis l'appliquer en entrée sur `GigabitEthernet0/0`.

## Exercice 5 — Anti-spoofing

Expliquer pourquoi la règle `deny ip 192.168.10.0 0.0.0.255 any` doit être placée sur l'interface WAN en sens `in`, et ce qui se passerait si elle était appliquée en sens `out`.
