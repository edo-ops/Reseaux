# Évaluation — Supervision SNMP, syslog et NTP

## Consignes

Répondez aux 10 questions (1 point chacune), puis traitez le scénario de dépannage (10 points). Total : **20 points**.

## Questions

**Q1.** Quel port UDP utilise l'interrogation SNMP ?

**Q2.** Quelle commande crée une communauté SNMP en lecture seule nommée `SurveillanceRO` ?

**Q3.** Quelle est la différence entre `RO` et `RW` ?

**Q4.** Quelle commande active réellement la génération des traps SNMP ?

**Q5.** Quelle commande déclare le collecteur syslog `192.168.10.50` ?

**Q6.** Avec `logging trap warnings`, quel est le niveau maximum transmis (donnez le chiffre) ?

**Q7.** Quelle commande affiche le tampon de logs local et les destinataires configurés ?

**Q8.** Quelle commande vérifie l'état de synchronisation de l'horloge ?

**Q9.** Quelle commande fait d'un routeur une source NTP de stratum 3 ?

**Q10.** Quelle commande affiche les erreurs CRC par interface ?

## Corrigé des questions

| Question | Réponse attendue |
| --- | --- |
| Q1 | UDP 161 |
| Q2 | `snmp-server community SurveillanceRO RO` |
| Q3 | `RO` autorise la lecture des MIB ; `RW` autorise aussi la modification via `SET` |
| Q4 | `snmp-server enable traps` |
| Q5 | `logging host 192.168.10.50` |
| Q6 | 4 (`warnings`) |
| Q7 | `show logging` |
| Q8 | `show ntp status` |
| Q9 | `ntp master 3` |
| Q10 | `show interfaces counters errors` |

## Scénario de dépannage — 10 points

Le serveur Packet Tracer affiche bien les messages syslog de R1, mais l'administrateur ne voit aucun message après un incident et constate que les horloges de R1 et du serveur diffèrent. `show ntp associations` affiche un point `.` devant `192.168.10.50`, et `show logging` indique `Logging to 192.168.10.50, trap level 2`.

1. Expliquez pourquoi le message `LINK-5-CHANGED` (niveau 5) n'apparaît pas chez le collecteur (2 points).
2. Donnez la commande pour corriger le filtre syslog (1 point).
3. Interprétez le `.` dans `show ntp associations` et donnez quatre vérifications à mener, commandes à l'appui (4 points).
4. Indiquez la commande de confirmation finale et la raison d'activer `service timestamps log datetime msec` (2 points).
5. Citez la commande permettant de vérifier que le processeur n'a pas saturé pendant l'incident (1 point).

### Corrigé du scénario

1. `trap level 2` (`critical`) n'autorise que les niveaux 0, 1 et 2. Le niveau 5 est supprimé avant l'envoi, donc le serveur ne peut pas l'afficher.
2. `R1(config)# logging trap informational` (niveau 6, inclut le niveau 5).
3. Le `.` signifie que le serveur est connu mais non sélectionné : l'horloge n'est pas synchronisée. Vérifications : `show running-config | include ntp` (présence de `ntp server 192.168.10.50`), `show ntp associations` (état du serveur), `ping 192.168.10.50` (connectivité), et sur le serveur PT l'activation du service **NTP** dans l'onglet **Services**. Vérifier aussi `ntp source GigabitEthernet0/0`.
4. Confirmation : `show ntp status` doit afficher `Clock is synchronized`, et `show ntp associations` un `*` devant `192.168.10.50`. `service timestamps log datetime msec` garantit que chaque message porte une date et l'heure avec millisecondes, indispensable pour corréler les événements entre équipements.
5. `show processes cpu history` : ses histogrammes 60 s, 60 min et 72 h permettent de voir une éventuelle pointe de charge au moment de l'incident. Compléter avec `show interfaces counters errors` si une erreur de couche physique est suspectée.

## Grille de notation /20

| Élément | Points |
| --- | --- |
| Questions Q1 à Q10 | 10 |
| Scénario — explication du filtre | 2 |
| Scénario — correction syslog | 1 |
| Scénario — interprétation NTP et vérifications | 4 |
| Scénario — confirmation et horodatage | 2 |
| Scénario — contrôle CPU | 1 |
| **Total** | **20** |
