# Exercices — TCP, UDP et ICMP

Les questions ci-dessous sont à traiter sans consulter les corrigés. Toutes les réponses s'appuient sur les commandes Cisco IOS vues dans le cours et sur la topologie du TP-01.

## Exercice 1 — Ports et protocoles

Un client ouvre la page `http://srv.exemple.local` puis résout ce nom avec le service DNS du serveur. Indiquez, pour chaque service, le numéro de port et le protocole de transport utilisés. Précisez pourquoi HTTP utilise une session et pas DNS.

## Exercice 2 — Handshake TCP

Décrivez les trois échanges du handshake TCP en indiquant les drapeaux positionnés et les informations contenues dans chaque segment. Que se passe-t-il si le serveur ne reçoit jamais le dernier `ACK` du client ?

## Exercice 3 — Fiabilité

Citez quatre mécanismes qui permettent à TCP de fiabiliser un transfert. Pour chacun, indiquez le champ de l'en-tête ou le processus impliqué. Expliquez pourquoi UDP ne propose pas ces mécanismes.

## Exercice 4 — Ping étendu et TTL

Sur R1, vous lancez `ping ip` vers 192.168.20.80 avec une taille de 1400 octets et le bit DF activé. Les cinq premières réponses sont reçues, puis les suivantes échouent lorsque la taille passe à 1800 octets. Interprétez ce résultat et donnez la commande Cisco IOS permettant de consulter la MTU de l'interface G0/0 de R2. Enfin, expliquez pourquoi le `traceroute` affiche d'abord 10.0.0.2 puis 192.168.20.80.

## Exercice 5 — Analyse de compteurs

Avant les tests, `show ip traffic` affichait `TCP: 12`, `UDP: 8` et `ICMP: 4`. Après une navigation HTTP, une requête DNS et un ping de cinq paquets, il affiche `TCP: 26`, `UDP: 12` et `ICMP: 15`. Calculez les différences, puis dites à quels tests elles correspondent. Quelle commande affiche la session TCP encore ouverte ?
