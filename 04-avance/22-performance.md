[← 21. Tunnels et réseaux overlay](21-tunnels-overlay.md) · [Sommaire](../README.md) · [23. Aide-mémoire Cisco IOS et Packet Tracer →](../05-reference-pratique/23-aide-memoire.md)

---

# 22. Mesurer et diagnostiquer les performances

## 22.1 Méthodologie et baselines

Le diagnostic de performance commence par une **baseline** : mesures de référence prises quand le réseau fonctionne normalement. Sans baseline, on confond facilement un incident avec un comportement habituel. Mesurez toujours la bande passante, la latence, la perte, les erreurs d'interface et la charge des équipements.

```text
Symptôme signalé
  -> Définir le périmètre (hôte, VLAN, WAN, routeur)
  -> Comparer à la baseline
  -> Vérifier interface, CPU, mémoire, routage, logs
  -> Modifier une variable à la fois
  -> Valider et documenter
```

⚠️ Un ralentissement applicatif n'est pas toujours un problème réseau : vérifiez aussi DNS, serveur, MTU, ACL et charge CPU de l'équipement.

## 22.2 Vérifier les interfaces et compteurs

Les erreurs physiques ou de saturation se voient d'abord sur les interfaces.

```cisco
Router# show interfaces GigabitEthernet0/0
Router# show interfaces GigabitEthernet0/0 counters errors
Router# show interfaces GigabitEthernet0/0 summary
Router# show ip interface brief
```

| Indicateur | Sens | Piste |
|---|---|---|
| CRC / input errors | Altération trame | Câble, port, duplex |
| Collisions / late collisions | Problème L2 | Duplex, hub, mauvaise négociation |
| Drops en entrée/sortie | Saturation ou politique | QoS, débit, CPU |
| Interface up/down | Instabilité lien | Câblage, SFP, configuration |

⚠️ Des compteurs non nuls ne suffisent pas : vérifiez s'ils augmentent pendant l'incident. Utilisez `clear counters` en fenêtre de maintenance pour repartir d'une base propre.

## 22.3 Charge équipement : CPU, mémoire, trafic

Un routeur saturé peut perdre des paquets, retarder le routage ou faire échouer le CEF en mode logiciel.

```cisco
Router# show processes cpu
Router# show processes cpu history
Router# show memory statistics
Router# show ip traffic
```

`show processes cpu` identifie une charge élevée ponctuelle ou constante. `show memory statistics` signale une pression mémoire. `show ip traffic` donne des compteurs globaux IP (paquets reçus, envoyés, erreurs, drops, ICMP, etc.).

| Commande | À surveiller | Résultat attendu sain |
|---|---|---|
| `show processes cpu` | CPU 5 min | Stable, loin de 100% |
| `show memory statistics` | Free memory | Pas de chute continue |
| `show ip traffic` | Drops, erreurs | Faibles ou expliqués |

## 22.4 Tests de connectivité : ping étendu et traceroute

Le `ping` étendu permet de tester taille, répétition, source, DF bit ou timeout. `traceroute` montre le chemin et les sauts où la latence augmente.

```cisco
Router# ping
Protocol [ip]:
Target IP address: 192.168.20.10
Repeat count [5]: 50
Datagram size [100]: 1400
Timeout in seconds [2]:
Extended commands [n]: y
Source address or interface: 192.168.10.1
Set DF bit in IP header? [no]: yes
Sweep range of sizes [n]:
```

```cisco
Router# traceroute 192.168.20.10
Router# traceroute 192.168.20.10 source GigabitEthernet0/0
```

⚠️ Un timeout ICMP ne prouve pas toujours une coupure : certains équipements filtrent ICMP. Interprétez avec `show interfaces`, `show ip route` et les logs.

## 22.5 CEF, debug et journaux

`show ip cef` permet de vérifier la présence d'une entrée de transfert dans la FIB. C'est utile quand le routage semble correct mais que le transfert est suspect.

```cisco
Router# show ip cef 192.168.20.10
Router# show ip cef
Router# show logging
Router# terminal monitor
Router# debug ip icmp
Router# undebug all
```

⚠️ **`debug ip icmp` est à utiliser avec prudence** : sur un équipement chargé, un debug peut augmenter la CPU et aggraver l'incident. Activez-le brièvement, ciblez le trafic, puis exécutez `undebug all`.

`show logging` corrèle les événements : flapping d'interface, changements HSRP, erreurs syslog, messages de voisinage.

## 22.6 Lab Packet Tracer

**Topologie** : `PC1 — SW1 — R1 — R2 — SW2 — PC2`. LAN1 `192.168.10.0/24`, lien R1-R2 `10.0.0.0/30`, LAN2 `192.168.20.0/24`. Baseline attendue : ping LAN à LAN < 10 ms dans Packet Tracer, 0% perte.

**Étape 1 — Collecter la baseline** :

```cisco
R1# show interfaces GigabitEthernet0/0/0
R1# show interfaces GigabitEthernet0/0/0 counters errors
R1# show processes cpu
R1# show memory statistics
R1# show ip traffic
R1# show ip cef 192.168.20.10
```

**Étape 2 — Tester le chemin** :

```cisco
R1# ping 192.168.20.10 repeat 50
R1# traceroute 192.168.20.10
R1# show logging
```

**Étape 3 — Debug contrôlé si ICMP échoue** :

```cisco
R1# debug ip icmp
R1# ping 192.168.20.10 repeat 5
R1# undebug all
```

**Résultats attendus** : les interfaces actives sont `up/up` sans compteurs d'erreurs qui augmentent, le CPU reste faible, `show ip cef` contient une entrée vers le réseau distant, le ping répété réussit à 100%, et `traceroute` montre R1 puis R2. Si des erreurs CRC augmentent, suspectez le lien ou le port ; si la CPU monte, inspectez les processus et limitez les debugs.

---

[← 21. Tunnels et réseaux overlay](21-tunnels-overlay.md) · [Sommaire](../README.md) · [23. Aide-mémoire Cisco IOS et Packet Tracer →](../05-reference-pratique/23-aide-memoire.md)
