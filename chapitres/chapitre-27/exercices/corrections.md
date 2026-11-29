# Corrigés détaillés — Méthodologie de dépannage

## Corrigé 1 — Classer les symptômes

| Symptôme | Couche prioritaire | Première commande |
|---|---|---|
| `down/down` | couche 1 : câble, port, `shutdown` | `show interfaces g0/1` |
| VLAN absent | couche 2 : VLAN non créé ou non autorisé | `show vlan brief` puis `show interfaces trunk` |
| `up/up` sans `ping` | couche 3 : adresse, masque, route | `show ip interface brief` puis `show ip route` |
| `ping` OK, SSH refusé | couche 4-7 : service ou ACL | `show access-lists` puis `show ip ssh` |

L'ordre importe : un défaut de couche 1 rend toutes les vérifications supérieures inutiles.

## Corrigé 2 — Délimiter un incident

Trois questions : depuis quand le problème existe-t-il ? Un seul poste ou plusieurs sont-ils touchés ? Quel service précisément échoue (HTTP, DNS, tout trafic) ?

Premières vérifications sur le routeur :

```cisco
R1# show clock
R1# show logging | include %LINK|%LINEPROTO|%SEC
R1# show ip interface brief
```

Ces sorties datent l'incident, révèlent un éventuel événement de liaison et montrent l'état des interfaces.

## Corrigé 3 — Lire une table de routage

`S` prouve qu'une route statique existe vers `192.168.20.0/24` via `10.0.0.2`. `C` prouve que `10.0.0.0/24` est connectée à `g0/0`, donc le saut suivant `10.0.0.2` est sur un réseau directement attaché. La route est bien présente : le défaut n'est pas une route manquante sur R1.

Ordre des vérifications :

1. `traceroute 192.168.20.10` pour voir où s'arrête le trafic.
2. Adresse et masque de l'hôte : une passerelle erronée donne un symptôme identique.
3. `ping 10.0.0.2` pour valider le saut suivant.
4. `show access-lists` sur R1 et sur le saut suivant pour exclure un filtrage.

## Corrigé 4 — Compteurs d'ACL

Zéro correspondance signifie qu'aucun paquet n'a atteint cette ligne, même si la liste est appliquée. Trois causes : le trafic SSH n'arrive pas jusqu'à l'interface (routage ou couche 2), une ligne précédente (`deny ip any any` placée avant) correspond en premier, ou le port TCP utilisé n'est pas 22. Vérifier l'ordre des lignes, l'interface d'application avec `show ip interface g0/0 | include access-list` et le flux réel avec un `debug` filtré par ACL.

⚠️ `clear access-list counters` permet de repartir de zéro avant un test, mais efface la preuve de l'état initial : à noter dans le journal.

## Corrigé 5 — Rapport d'incident

- **Périmètre** : PC1 et R1 normaux ; PC2 derrière SW2 ne joint pas `192.168.10.1`.
- **Étapes** : `show interfaces trunk` sur SW1 et SW2 ; `show vlan brief` sur les deux switches ; `show ip route` sur R1 ; `show access-lists`.
- **Observation clé** : liens `up/up`, VLAN 10 présent localement, mais « Vlans allowed on trunk » = 20 côté SW1 et 10,20 côté SW2.
- **Cause racine** : la commande `switchport trunk allowed vlan 20` a remplacé la liste autorisée au lieu de l'étendre.
- **Correctif** : `switchport trunk allowed vlan add 10` sur SW1 `g0/1`, puis `copy running-config startup-config`.
- **Vérification** : `ping 192.168.10.1` et `ping 192.168.10.10` depuis PC2 donnent cinq réponses ; `show interfaces trunk` liste 10 et 20.
- **Livrables** : journal d'incident, plan d'adressage inchangé mais confirmé, diagramme annoté du trunk, archive de configuration de SW1.
