# 17. Évaluation — ACL standards et étendues

## Questions (10 points)

1. Que se passe-t-il si aucune ligne d'une ACL ne correspond à un paquet ?
2. Dans quel ordre Cisco IOS évalue-t-il les lignes d'une ACL ?
3. Quelle est la plage numérotée d'une ACL étendue ?
4. Quel critère supplémentaire une ACL étendue examine-t-elle par rapport à une ACL standard ?
5. Quel masque générique désigne le réseau `192.168.10.0/24` ?
6. À quelle commande reconnaît-on une ACL standard nommée ?
7. Quelle commande applique l'ACL `LAN-POLICY` en entrée sur `Gi0/0` ?
8. Quelle commande affiche les compteurs de correspondances par ligne ?
9. Pourquoi une ACL standard doit-elle être placée près de la destination ?
10. Quelle règle anti-spoofing refuse les sources appartenant au LAN `192.168.10.0/24` sur l'interface WAN ?

## Corrigé

1. Le deny implicite final rejette le paquet.
2. De haut en bas, avec arrêt à la première correspondance.
3. `100-199` et `2000-2699`.
4. L'adresse destination, le protocole et le numéro de port.
5. `0.0.0.255`.
6. `ip access-list standard nom`.
7. `ip access-group LAN-POLICY in` en mode de configuration de l'interface.
8. `show access-lists`.
9. Parce qu'elle ne connaît que la source : placée près de la source, elle bloquerait aussi les destinations autorisées.
10. `deny ip 192.168.10.0 0.0.0.255 any`, appliquée en sens `in` sur l'interface WAN.

## Grille de notation sur 20

| Critère | Points |
|---|---|
| Questions 1 à 5 : principes, plages, masque générique | 10 |
| Questions 6 à 10 : syntaxe, application, vérification, anti-spoofing | 5 |
| Scénario : identification de la cause et commandes `show` pertinentes | 3 |
| Cohérence des correctifs proposés et respect de l'ordre des lignes | 2 |

## Scénario de dépannage

**Situation.** Depuis `PC-LAN`, le ping vers `SRV-EXT` fonctionne mais l'ouverture de `http://198.51.100.10` échoue. `show access-lists` indique 12 correspondances sur la ligne `10 permit icmp any any`, 0 sur `20 permit tcp any any eq 80` et 27 sur `40 deny ip any any log`.

**Analyse attendue.**

1. Le ping augmentant le compteur de la ligne 10, l'ACL est bien appliquée dans le bon sens sur `Gi0/0`.
2. Le compteur de la ligne 20 reste à zéro : le trafic HTTP n'est pas reconnu comme `eq 80`, ou le serveur n'écoute pas sur le port 80.
3. Vérifier dans Packet Tracer que le service **HTTP** est activé sur `SRV-EXT` et que l'URL ne comporte pas un autre port.
4. Vérifier l'ordre de la liste avec `show access-lists` : une règle plus haut pourrait intercepter le trafic TCP.
5. Si le client utilise un port non standard, ajouter une ligne `permit tcp any any eq 8080` avant le `deny` avec un numéro de séquence adapté, puis recommencer le test et contrôler les compteurs.
