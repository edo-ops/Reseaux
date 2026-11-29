# Évaluation — Chapitre 11 : DHCP et DNS avec Cisco IOS et Packet Tracer

## Questions (10 points)

1. Que signifient les quatre lettres de DORA ?
2. Quels ports UDP sont utilisés par DHCP ?
3. Quelle commande réserve l'adresse `192.168.10.1` avant création d'un pool ?
4. Quel paramètre du pool distribue la passerelle aux clients ?
5. Quel paramètre distribue l'adresse du serveur DNS ?
6. Pourquoi un DHCP Discover ne traverse-t-il pas un routeur ?
7. Sur quelle interface faut-il configurer `ip helper-address` ?
8. Quelle commande affiche les baux actifs du serveur DHCP IOS ?
9. Quelle commande permet au routeur d'interroger un serveur DNS ?
10. Que contient la sortie de `show hosts` ?

## Scénario de dépannage (10 points)

PC1 est configuré en DHCP mais affiche l'adresse auto-attribuée `169.254.x.x`. Sur R1, `show ip dhcp binding` est vide et `show ip dhcp pool` indique un pool `VLAN10` couvrant bien `192.168.10.0/24`. Le serveur DNS `192.168.10.53` répond au ping. Décrire la démarche pour identifier la cause et rétablir l'attribution.

## Corrigé des questions

1. Discover, Offer, Request, ACK.
2. Port 67 côté serveur, port 68 côté client.
3. `ip dhcp excluded-address 192.168.10.1`.
4. `default-router`.
5. `dns-server`.
6. C'est un broadcast limité à `255.255.255.255`, non routé par défaut.
7. Sur l'interface du segment qui reçoit les clients, côté client et non côté serveur.
8. `show ip dhcp binding`.
9. `ip name-server <adresse du serveur DNS>` (avec `ip domain-name` pour les noms courts).
10. Le cache DNS du routeur : noms résolus, adresses, types et date d'expiration.

## Corrigé du scénario

- L'adresse `169.254.x.x` prouve que le client n'a reçu aucune offre : le problème se situe avant l'ACK, pas au niveau DNS.
- Vérifier la continuité physique et le VLAN : `show interfaces status` sur le switch, `show interfaces GigabitEthernet0/0` sur R1, et confirmer que le port du PC est dans le VLAN 10.
- Vérifier que l'exclusion n'a pas supprimé toute la plage et que la passerelle du pool est bien `192.168.10.1`.
- Contrôler qu'il existe un pool correspondant exactement au réseau du client ; un pool `192.168.20.0/24` ne répondra jamais à un client `192.168.10.0/24`.
- Regarder `show ip dhcp conflict` : une adresse en conflit peut être retirée de la plage distribuable.
- Utiliser `debug ip dhcp server events`, relancer la demande sur PC1 puis `undebug all` : on voit si le Discover arrive et si l'offre est émise.
- Après correction, `show ip dhcp binding` doit afficher une entrée `Automatic` et le PC doit recevoir une adresse du pool.

## Grille de notation sur 20

| Élément | Points |
|---|---|
| Questions 1 à 5 | 5 × 1 = 5 |
| Questions 6 à 10 | 5 × 1 = 5 |
| Scénario : diagnostic à partir de `169.254.x.x` | 3 |
| Scénario : vérifications IOS et cohérence du pool | 3 |
| Scénario : correction et preuve par `show ip dhcp binding` | 4 |
| **Total** | **20** |
