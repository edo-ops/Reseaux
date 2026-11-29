# 16. Évaluation — NAT et PAT

## Questions (10 points)

1. Quelle différence existe-t-il entre une adresse inside local et une adresse inside global ?
2. Pourquoi le masque générique de `192.168.10.0/24` est-il `0.0.0.255` ?
3. Quelle commande active le PAT sur l'adresse de l'interface `GigabitEthernet0/1` avec l'ACL 1 ?
4. Que signifie le mot clé `overload` ?
5. Quelle commande publie `192.168.10.10:80` en `203.0.113.1:8080` ?
6. Pourquoi ajoute-t-on `extendable` à une traduction statique TCP quand un PAT existe déjà ?
7. Quelle commande affiche le nombre de traductions actives, les hits et les interfaces concernées ?
8. Quelle commande supprime immédiatement toutes les traductions dynamiques ?
9. Dans le sens entrant, comment R1 sait-il vers quelle machine interne transmettre une réponse PAT ?
10. Quelle différence de comportement existe-t-il entre PAT et NAT statique pour une connexion initiée depuis Internet ?

## Corrigé

1. L'inside local est l'adresse privée réelle sur le LAN ; l'inside global est l'adresse publique vue depuis l'extérieur.
2. Le masque générique est l'inverse du masque réel : `255.255.255.0` devient `0.0.0.255`.
3. `ip nat inside source list 1 interface GigabitEthernet0/1 overload`.
4. Il autorise la réutilisation de l'adresse de l'interface pour plusieurs sessions, différenciées par les ports : c'est le PAT.
5. `ip nat inside source static tcp 192.168.10.10 80 203.0.113.1 8080 extendable`.
6. Pour éviter le conflit d'adresse globale entre la règle statique et la règle PAT.
7. `show ip nat statistics`.
8. `clear ip nat translation *`.
9. Il consulte la table des traductions : l'entrée dynamique associe inside global, port, inside local et outside global.
10. Le NAT statique l'accepte car la correspondance est permanente ; le PAT la refuse car aucune session interne n'a été ouverte.

## Grille de notation sur 20

| Critère | Points |
|---|---|
| Questions 1 à 5 : vocabulaire, masque générique, commandes PAT et publication | 10 |
| Questions 6 à 10 : `extendable`, supervision, purge, sens du trafic | 5 |
| Configuration complète du scénario de dépannage (commandes cohérentes) | 3 |
| Justification et ordre des étapes de vérification | 2 |

## Scénario de dépannage

**Situation.** Dans le TP du chapitre, `SRV-EXT` ne parvient pas à ouvrir `http://203.0.113.1:8080`. Le ping de `PC-LAN` vers `198.51.100.10` fonctionne et `show ip nat translations` affiche bien les sessions PAT, mais aucune ligne `tcp 203.0.113.1:8080`.

**Analyse attendue.**

1. Vérifier la règle statique : `show running-config | include ip nat inside source`. Si la ligne est absente, la ressaisir avec `extendable`.
2. Vérifier que le service HTTP est actif sur `SRV-WEB` dans l'onglet **Services** de Packet Tracer.
3. Vérifier la passerelle de `SRV-WEB` : `192.168.10.1` ; sans elle, la réponse HTTP ne revient pas vers R1.
4. Vérifier `show ip nat translations` depuis le client externe : l'entrée `tcp 203.0.113.1:8080` doit apparaître avec `192.168.10.10:80` en inside local.
5. Si une ancienne entrée erronée persiste, exécuter `clear ip nat translation *` puis retenter la connexion.
