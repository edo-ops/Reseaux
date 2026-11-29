[← 5. ICMP, ping, traceroute et MTU](05-icmp-mtu.md) · [Sommaire](../README.md) · [7. Tables de routage et routage statique →](../02-routage-services/07-tables-de-routage.md)

---

# 6. Capturer et analyser le trafic

## 6.1 Simulation et inspecteur PDU

Packet Tracer offre le mode **Realtime** (trafic continu) et le mode
**Simulation** (temps arrêté, chaque PDU devient un objet cliquable). C'est
l'outil principal du cours pour voir l'encapsulation et le chemin des paquets.

| Élément | Rôle |
|---|---|
| *Event List Filters* | n'afficher que ARP, ICMP, TCP, HTTP… |
| *Capture / Play* | avancer pas à pas ou lire la séquence |
| *Auto Capture* | capturer automatiquement les événements |
| *Delete / Reset Simulation* | effacer les PDU et repartir |

Basculez en Simulation (coin inférieur droit), placez un *Simple PDU* du PC
vers le serveur, puis cliquez sur *Capture/Play*.

Cliquer une enveloppe ouvre l'inspecteur : vue **OSI Model** (couches
traversées) et vue **PDU Details** (en-têtes à chaque étape).

```text
PDU Details — ARP Request (sortie de PC-A)
 Ethernet II : dest FFFF.FFFF.FFFF, src 0060.5C1D.44E2, type 0x0806
 ARP         : sender 0060.5C1D.44E2 / 192.168.10.10
               target 0000.0000.0000 / 192.168.10.1
```

À chaque saut, comparez en-têtes entrant et sortant : le switch ne touche pas
aux IP, le routeur réécrit les MAC et décrémente le TTL.

> ⚠️ Une requête ARP en broadcast reste dans le même VLAN. Si la PDU s'arrête
> au switch, vérifiez `show vlan brief` et `show interfaces trunk`.

## 6.2 debug, logging et commandes show

La Simulation donne le chemin ; les `debug` donnent la trace côté équipement.

```text
R1# debug arp
R1# debug ip icmp
R1# ping 192.168.10.10
R1# show logging
R1# undebug all
```

```text
*Mar  1 00:12:34.115: ARP: hv 0060.5C1D.44E2, ipp 192.168.10.10
*Mar  1 00:12:34.119: ICMP: echo reply sent, src 192.168.10.1, dst 192.168.10.10
```

| Commande | Information |
|---|---|
| `debug arp` | requêtes/réponses ARP |
| `debug ip icmp` | echo, unreachable, time-exceeded, frag needed |
| `show logging` | buffer horodaté des messages |
| `show ip traffic` | compteurs cumulés par protocole |
| `show arp`, `show mac address-table` | état final des caches |

```text
R1# show arp
R1# show ip interface brief
R1# show ip traffic
SW# show mac address-table
SW# show interfaces status
```

Si l'inspecteur affiche une requête ARP mais que `show arp` reste vide, la trame
n'a jamais atteint l'interface : cherchez du côté du VLAN, du trunk ou du câble.

> ⚠️ `debug` est verbeux et consomme CPU : un seul à la fois, puis
> `undebug all`. En production, jamais sans fenêtre de maintenance.

## 6.3 Lab Packet Tracer

**PC-A**, **SW-2960**, **R1 (1941)** et **Server** sur `192.168.10.0/24`.

```text
 PC-A 192.168.10.10 ─ Fa0/1 ─ SW ─ Fa0/24 ─ GE0/0 R1 192.168.10.1
 Server 192.168.10.80 ─ Fa0/2 ┘
```

1. Configurez les adresses et passerelles, vérifiez le ping en **Realtime**.
2. Passez en **Simulation** ; dans *Event List Filters*, gardez **ARP** et **ICMP**.
3. Cliquez sur *Simple PDU*, puis sur PC-A et sur le serveur.
4. Avec *Capture/Play*, observez : ARP request (broadcast), ARP reply, puis
   echo request ICMP.
5. Ouvrez chaque enveloppe, onglet **PDU Details** : relevez MAC source/dest,
   IP source/dest et TTL.
6. Sur R1, tapez `debug arp` et `debug ip icmp`, relancez un ping, puis
   `show logging` et `undebug all`.

```text
R1# show arp
R1# show logging
SW# show mac address-table
R1# write memory
```

```text
1. ARP request  : PC-A → FFFF.FFFF.FFFF
2. ARP reply    : serveur → PC-A (MAC du serveur)
3. ICMP echo    : 192.168.10.10 → 192.168.10.80, TTL=64
4. ICMP reply   : 192.168.10.80 → 192.168.10.10, TTL=64
5. show arp     : entrées pour .10 et .80
```

> ⚠️ Utilisez *Delete* entre deux scénarios pour ne pas relire d'anciennes PDU.
> Après changement d'adresse, `clear arp-cache` sur R1 et redémarrez.

> ⚠️ N'observez que vos équipements ou avec autorisation explicite : un journal
> peut contenir mots de passe, cookies et MAC (RGPD).

## 6.4 Méthode d'analyse

Wireshark peut servir de complément optionnel sur un trafic réel, mais Packet
Tracer suffit pour ce cours.

1. Formuler une hypothèse (« la passerelle ne répond pas en ARP »).
2. Filtrer les événements au protocole concerné.
3. Ouvrir la PDU au premier point de défaillance et lire les en-têtes.
4. Confirmer avec `show arp`, `show mac address-table`, `show ip traffic`.
5. Corréler avec `show logging`, corriger, refaire le test.

---

[← 5. ICMP, ping, traceroute et MTU](05-icmp-mtu.md) · [Sommaire](../README.md) · [7. Tables de routage et routage statique →](../02-routage-services/07-tables-de-routage.md)
