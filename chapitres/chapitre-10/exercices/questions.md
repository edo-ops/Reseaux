# Exercices — Chapitre 10 : EtherChannel et agrégation de liens

Répondre par écrit avant de consulter les corrigés. Aucune réponse n'est donnée dans ce fichier.

## Exercice 1 — Modes de négociation

Un administrateur configure `channel-group 1 mode passive` sur SW1 et `channel-group 1 mode passive` sur SW2. Le câblage est correct et les ports sont `up/up`. Expliquer pourquoi `show etherchannel summary` n'affiche aucun `Po1`, puis proposer deux corrections compatibles.

## Exercice 2 — Exigences de cohérence

Sur un canal prévu en trunk, l'ingénieur a laissé `Fa0/1` en `switchport access vlan 10` et configuré `Fa0/2` en trunk. Le membre `Fa0/1` apparaît `suspended`. Indiquer trois paramètres qui doivent être identiques sur tous les membres, et préciser sur quelle interface appliquer la correction.

## Exercice 3 — Équilibrage de charge

Un canal de deux liens FastEthernet transporte un unique transfert TCP entre deux PC. L'administrateur s'étonne que le débit total ne dépasse pas 100 Mbit/s. Expliquer le rôle de `port-channel load-balance src-dst-ip` et justifier cette observation.

## Exercice 4 — Lecture de sortie

Déchiffrer les éléments suivants issus de `show etherchannel summary` :

```text
Group  Port-channel  Protocol    Ports
------+-------------+-----------+---------------------
1      Po1(SU)        LACP        Fa0/1(P) Fa0/2(D)
```

Préciser l'état du lien logique, le protocole utilisé, l'état de chaque membre et l'action à mener pour réintégrer `Fa0/2`.

## Exercice 5 — Coupure et STP

Deux switches sont reliés par deux câbles sans EtherChannel ; STP bloque l'un des deux ports. Comparer cette situation avec un EtherChannel LACP de deux membres : que se passe-t-il lors de la coupure du câble actif dans chaque cas ? Citer la commande IOS permettant de confirmer l'état du canal après coupure.
