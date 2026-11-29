# Exercices — Chapitre 11 : DHCP et DNS avec Cisco IOS et Packet Tracer

Répondre par écrit avant de consulter les corrigés. Aucune réponse n'est donnée dans ce fichier.

## Exercice 1 — Séquence DORA

Dans l'ordre, nommer les quatre messages échangés entre un client DHCP et un serveur IOS. Pour chacun, préciser s'il s'agit d'un broadcast ou d'un unicast et indiquer l'information principale transportée.

## Exercice 2 — Exclusions

Un routeur doit distribuer le réseau `172.16.50.0/24`. La passerelle est `172.16.50.1`, le serveur DNS est `172.16.50.53` et les adresses `.2` à `.9` sont réservées aux imprimantes. Écrire les commandes IOS d'exclusion, puis la configuration complète du pool `Atelier` avec passerelle, DNS, domaine `atelier.local` et bail de 3 jours.

## Exercice 3 — Relais DHCP

PC2 est branché sur le VLAN 20 du routeur R2, tandis que le serveur DHCP est R1 sur le VLAN 10. Expliquer pourquoi PC1 reçoit une adresse mais pas PC2, et donner la commande à saisir sur R2 ainsi que l'élément à vérifier sur R1.

## Exercice 4 — DNS sur routeur et sur PC

Un administrateur a créé l'enregistrement `A` `www.reseau.local` → `192.168.10.80` sur le serveur Packet Tracer. Sur le routeur, `show hosts` reste vide. Proposer trois vérifications, puis la configuration IOS permettant au routeur de résoudre ce nom. Quelle commande le PC utilise-t-il pour tester la résolution ?

## Exercice 5 — Interprétation de bail

La sortie de `show ip dhcp binding` affiche `192.168.10.11` avec le type `Automatic` et une date d'expiration. Expliquer la signification de `Automatic`, indiquer quelle commande affiche le réseau et la passerelle du pool utilisé, et dire comment libérer immédiatement ce bail pour le test.
