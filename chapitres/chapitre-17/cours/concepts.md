# 17. Concepts — ACL standards et étendues

## 17.1 Définition et principe d'évaluation

Une ACL (Access Control List) est une liste ordonnée d'instructions `permit` ou `deny`. Cisco IOS évalue les lignes de haut en bas et s'arrête à la première correspondance. Aucune ligne ne correspond ? Le paquet est alors rejeté par le **deny implicite** placé en fin de liste.

| Propriété | Conséquence |
|---|---|
| Ordre séquentiel | La première ligne qui correspond décide du sort du paquet |
| deny implicite | Tout ce qui n'est pas explicitement autorisé est refusé |
| Une ACL par sens et par interface | `ip access-group` s'applique en `in` ou en `out` |
| Liste vide | Une ACL vide bloque tout le trafic concerné |

⚠️ Une ACL ne filtre que le trafic qui traverse l'interface où elle est appliquée. Le trafic généré par le routeur lui-même n'est pas concerné.

## 17.2 Standards et étendues

| Critère | Standard | Étendue |
|---|---|---|
| Plage numérotée | `1-99` et `1300-1999` | `100-199` et `2000-2699` |
| Critères inspectés | Adresse source uniquement | Source, destination, protocole, port |
| Nom possible | Oui, avec `ip access-list standard` | Oui, avec `ip access-list extended` |
| Emplacement conseillé | Près de la destination | Près de la source |
| Exemple d'usage | Autoriser un seul poste vers tout | Autoriser HTTP mais refuser Telnet |

Une ACL standard placée près de la source interdirait tout le trafic de cette source, y compris vers des réseaux autorisés : elle doit donc être positionnée au plus près de la destination. Une ACL étendue, plus précise, peut être placée près de la source pour économiser de la bande passante.

## 17.3 Le masque générique (wildcard)

Le masque générique dit quels bits de l'adresse doivent correspondre :

- `0` : le bit doit être identique ;
- `1` : le bit est indifférent ;
- `0.0.0.0` : une seule adresse, équivalent du mot clé `host` ;
- `255.255.255.255` : n'importe quelle adresse, équivalent de `any`.

| Adresse à désigner | Masque générique | Équivalent |
|---|---|---|
| `192.168.10.15` seul | `0.0.0.0` | `host 192.168.10.15` |
| `192.168.10.0/24` | `0.0.0.255` | `192.168.10.0 0.0.0.255` |
| `192.168.10.0/25` | `0.0.0.127` | `192.168.10.0 0.0.0.127` |
| Toutes les adresses | `255.255.255.255` | `any` |

⚠️ Le masque générique est le complément du masque de sous-réseau, pas le masque lui-même : pour `/24`, on écrit `0.0.0.255` et non `255.255.255.0`.

## 17.4 Types de trafic à contrôler

Une ACL étendue peut nommer le protocole IP, TCP, UDP, ICMP ou EIGRP. Pour TCP et UDP, on précise le port source ou destination avec `eq`, `gt`, `lt`, `neq` ou `range`. ICMP utilise un type (`echo`, `echo-reply`) plutôt qu'un numéro de port.

## 17.5 Anti-spoofing

L'anti-spoofing consiste à refuser sur une interface externe tout paquet dont l'adresse source appartient à un réseau privé RFC 1918 ou au réseau interne lui-même. Une telle adresse ne peut pas légitimement arriver d'Internet.

| Règle | Effet |
|---|---|
| `deny ip 192.168.10.0 0.0.0.255 any` | Bloque une usurpation du LAN interne |
| `deny ip 10.0.0.0 0.255.255.255 any` | Bloque une source privée classe A |
| `permit ip any any` | Autorise le reste après les refus |

## 17.6 Bonnes pratiques

1. Rédiger la liste sur papier avant de la saisir.
2. Placer les règles spécifiques avant les règles générales.
3. Terminer par `permit ip any any` ou accepter le deny implicite.
4. Appliquer l'ACL à la bonne interface et dans le bon sens.
5. Vérifier avec `show access-lists` et les compteurs de correspondances.

⚠️ Si une ACL est appliquée aux lignes VTY, garder une session console ouverte : une règle mal ordonnée peut couper l'accès distant à distance.
