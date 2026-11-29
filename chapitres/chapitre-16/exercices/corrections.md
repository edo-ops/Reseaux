# 16. Corrigés détaillés

## Exercice 1 — Vocabulaire

| Terme | Adresse | Explication |
|---|---|---|
| Inside local | `192.168.10.20` | Adresse réelle de la PC sur le LAN privé |
| Inside global | `203.0.113.1` | Adresse publique vue par le serveur externe |
| Outside global | `198.51.100.10` | Adresse réelle du serveur sur Internet |
| Outside local | `198.51.100.10` | Adresse du serveur telle que vue depuis le LAN |

⚠️ Si un PAT réécrit le port source, l'inside global est en réalité le couple `203.0.113.1:port`. L'adresse IP seule ne suffit pas à identifier une session.

## Exercice 2 — Masque générique

Le masque générique est le complément bit à bit du masque `255.255.255.0`, soit `0.0.0.255`.

```cisco
R1(config)# access-list 1 permit 172.16.32.0 0.0.0.255
```

Les octets à `0` du masque générique imposent une correspondance exacte (`172`, `16`, `32`) ; l'octet à `255` accepte toute valeur de `0` à `255` dans le dernier octet.

## Exercice 3 — Choix du mode

Pour les 40 postes, utiliser le PAT avec l'adresse de l'interface WAN :

```cisco
R1(config)# access-list 1 permit 10.0.0.0 0.0.0.255
R1(config)# ip nat inside source list 1 interface GigabitEthernet0/1 overload
```

Pour le serveur, ajouter une traduction statique TCP avec `extendable` afin de coexister avec le PAT sur la même adresse globale :

```cisco
R1(config)# ip nat inside source static tcp 10.0.0.5 80 203.0.113.1 8080 extendable
```

Le NAT dynamique sans `overload` ne convient pas : une seule adresse publique ne peut pas desservir 40 sessions simultanées.

## Exercice 4 — Lecture de table

- La session ICMP a été initiée par `192.168.10.20` : c'est la machine interne qui apparaît en inside local avec un identifiant `4`.
- L'adresse publique utilisée est `203.0.113.1`, commune aux deux lignes.
- La première ligne est la publication permanente : le champ `Outside local` vaut `---`, signature d'une traduction statique. Elle ne dépend d'aucune session sortante.

## Exercice 5 — Dépannage

| Cause possible | Commande de vérification |
|---|---|
| `Gi0/1` n'est pas déclarée `ip nat outside` | `show running-config interface GigabitEthernet0/1` |
| L'ACL 1 ne contient pas le réseau du PC ou utilise le masque réel | `show access-lists` |
| Aucune règle `ip nat inside source` n'est configurée | `show running-config \| include ip nat` |
| Route par défaut absente ou pointant vers le mauvais saut | `show ip route` |
| Interface WAN à l'état `down/down` | `show ip interface brief` |

Après correction, `debug ip nat` confirme la création de l'entrée au moment du ping. Pour repartir d'un état propre : `clear ip nat translation *`.
