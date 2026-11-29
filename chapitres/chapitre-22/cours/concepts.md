# Concepts — QoS avec MQC

## Pourquoi une QoS ?

Un lien WAN a une capacité finie. Sans règle particulière, le routeur traite les paquets dans l'ordre d'arrivée (best effort) : un gros transfert peut retarder une conversation vocale. La QoS applique un **traitement différencié** par classe de trafic.

⚠️ La QoS ne crée jamais de bande passante supplémentaire : elle déplace la congestion vers les flux les moins prioritaires.

## Le modèle DiffServ et le champ DSCP

Le champ DSCP occupe les 6 bits supérieurs du champ ToS de l'en-tête IPv4 (octet 1). Les routeurs intermédiaires lisent cette valeur sans examiner l'application.

| Famille | Valeur DSCP | Décimale | Usage typique |
| --- | --- | --- | --- |
| Best effort | `CS0` | 0 | Trafic ordinaire par défaut |
| Expedited Forwarding | `EF` | 46 | Voix, faible latence et faible gigue |
| Assured Forwarding | `AF11` \| `AF12` \| `AF13` | 10 \| 12 \| 14 | Classe 1, trois niveaux de perte |
| Assured Forwarding | `AF21` \| `AF22` \| `AF23` | 18 \| 20 \| 22 | Classe 2, données importantes |
| Class Selector | `CS3` \| `CS4` | 24 \| 32 | Signalisation, vidéo conférence |

Les trois derniers bits du suffixe AF indiquent la probabilité de perte relative : `AFx1` est protégé, `AFx3` est le plus sacrifice.

⚠️ Un marquage DSCP n'a d'effet que si chaque équipement du chemin applique une politique cohérente. Un paquet marqué `EF` sur R1 reste ordinaire si R2 ne le classe pas.

## Les trois objets du MQC

| Objet | Rôle | Exemple IOS |
| --- | --- | --- |
| `class-map` | Sélectionne le trafic (critères) | `match dscp ef` \| `match access-group 10` |
| `policy-map` | Associe des actions à chaque classe | `priority 128` \| `bandwidth 256` |
| `service-policy` | Applique la politique à une interface | `service-policy output PM_WAN` |

Une `class-map` de type `match-any` retient un paquet dès qu'un critère est vrai ; `match-all` exige que tous les critères soient vrais. La classe `class-default` capture tout le trafic non classé.

## Les quatre actions de traitement

| Action | Commande | Comportement |
| --- | --- | --- |
| Priorité stricte | `priority` | File dédiée, servie en premier ; risque d'affamer les autres classes |
| Bande garantie | `bandwidth` | Part minimale réservée, le reste reste partageable |
| Policing | `police` | Dépassement **jeté** ou remarqué immédiatement, sans mise en mémoire |
| Shaping | `shape` | Dépassement **mis en file** et étalé ; ajoute de la latence |

La priorité stricte est recommandée pour la voix avec une limite explicite (valeur en kbit/s ou pourcentage) afin qu'un flux EF ne monopolise pas le lien.

⚠️ Après `priority`, la commande `bandwidth` dans la même classe est refusée par IOS : priorité et bande garantie sont deux logiques de file d'attente distinctes.

## Auto QoS en aperçu

`auto qos` génère automatiquement des `class-map`, `policy-map` et `service-policy` à partir de modèles Cisco (voix, vidéo, data). C'est un point de départ pratique, mais les valeurs générées doivent être relues et adaptées au lien réel.

⚠️ **Le support QoS est partiel dans Cisco Packet Tracer.** Les commandes MQC essentielles (`class-map`, `policy-map`, `service-policy`, `show policy-map interface`) sont acceptées, mais certains mécanismes (file de priorité réelle, compteurs de `police` et `shape`, `auto qos`, SNMP QoS MIB) peuvent ne pas être simulés. Le TP s'appuie donc sur la configuration et les affichages IOS, pas sur une mesure de latence.

## À retenir

- EF = 46, faible latence ; AF = classes avec niveaux de perte.
- Classer, marquer, traiter, vérifier : cet ordre reste toujours le même.
- `police` jette, `shape` attend ; `priority` passe en premier.
- `show policy-map interface` est la preuve de configuration sur le terrain.
