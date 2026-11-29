[← 6. Capturer et analyser le trafic](../01-fondamentaux/06-captures.md) · [Sommaire](../README.md) · [8. Routage dynamique : RIP, OSPF, BGP →](08-routage-dynamique.md)

---

# 7. Tables de routage et routage statique

## 7.1 Lire la table de routage Cisco IOS

Un routeur ne cherche pas un hôte : il cherche le **préfixe** le plus adapté, puis résout le prochain saut en ARP. La commande de référence est `show ip route` ; ajoutez un préfixe pour cibler une recherche.

```bash
show ip route
show ip route static
show ip route 10.10.20.0
show ip route 0.0.0.0
```

```text
R1# show ip route 10.10.20.0
Routing entry for 10.10.20.0/24
  Known via "static", distance 1, metric 0
  Routing Descriptor Blocks:
  * 192.168.56.254, via GigabitEthernet0/1
      Route metric is 0, traffic share count is 1
```

La ligne `Known via "static", distance 1, metric 0` indique la **source** de la route, sa **distance administrative** et sa **métrique**. Une entrée précédée de `*` est le prochain saut retenu.

## 7.2 Codes, types de routes et distance administrative

| Code | Type | Origine | Distance administrative |
|---|---|---|---|
| `C` | Connectée | Interface active avec IP | 0 |
| `S` | Statique | `ip route` | 1 |
| `D` | EIGRP | Protocole dynamique | 90 |
| `O` | OSPF | Protocole dynamique | 110 |
| `R` | RIP | Protocole dynamique | 120 |
| `B` | BGP | eBGP / iBGP | 20 / 200 |

Quand plusieurs sources annoncent le même préfixe, la **plus petite distance administrative** gagne ; la métrique ne départage que les routes d'une même source. Une route statique `S` écrase donc toujours une route OSPF, même si cette dernière a un meilleur coût.

```text
S    10.10.0.0/16 [1/0] via 192.168.56.254
O    10.20.0.0/16 [110/20] via 192.168.56.253, 00:03:12, GigabitEthernet0/1
C    192.168.56.0/24 is directly connected, GigabitEthernet0/1
```

Le crochet `[1/0]` se lit `[distance/métrique]`. La route connectée n'a pas de `via` : le prochain saut est le destination finale sur le lien.

## 7.3 Longest prefix match

Le routeur retient toujours le préfixe **le plus long** (le plus spécifique), indépendamment de l'ordre de saisie des commandes `ip route`.

```text
Destination 10.10.20.30 :
  0.0.0.0/0       → R2 (route par défaut)
  10.10.0.0/16    → R3
  10.10.20.0/24   → R4   ← retenu (/24 est le plus long)

Destination 10.10.99.5 :
  0.0.0.0/0       → R2
  10.10.0.0/16    → R3          ← retenu
```

Une route plus courte ne gagne jamais contre une route plus longue : pour la faire passer, il faut retirer la route spécifique (`no ip route …`) ou jouer sur une distance administrative plus faible (route statique « flottante », §7.4).

## 7.4 Routes statiques et route par défaut

Syntaxe IOS : `ip route <réseau> <masque> <prochain-saut|interface> [distance] [permanent]`.

```bash
ip route 10.10.0.0 255.255.0.0 192.168.56.254
ip route 0.0.0.0 0.0.0.0 203.0.113.1
ip route 0.0.0.0 0.0.0.0 203.0.113.2 200
```

Une route **entièrement spécifiée** via l'interface de sortie (`ip route 10.20.0.0 255.255.0.0 GigabitEthernet0/2 5`) évite une double recherche ARP, mais exige un lien point-à-point ou un prochain saut directement connecté. La dernière ligne est une **route statique flottante** : distance 200, elle ne devient active que si le défaut principal disparaît (secours FAI, tunnel VPN).

⚠️ N'utilisez `ip route 0.0.0.0 0.0.0.0` que sur le routeur qui possède la sortie vers Internet. Un routeur interne qui apprend son défaut par OSPF ne doit **pas** en avoir un second saisi à la main, sous peine de chemins asymétriques.

## 7.5 Routes d'appel et surveillance

```bash
ip route 198.51.100.0 255.255.255.0 Null0
clear ip route *
debug ip routing
```

`Null0` est l'interface « trou noir » d'IOS : les paquets correspondants sont détruits sans réponse ICMP. Elle sert à résumer un agrégat (éviter une boucle avec une route par défaut) ou à filtrer un préfixe indésirable. `clear ip route *` force un recalcul de la table ; `debug ip routing` affiche chaque insertion/retrait, à désactiver avec `no debug ip routing`.

## 7.6 Dépannage

| Symptôme | Cause probable | Commande de diagnostic |
|---|---|---|
| `Network unreachable` | Aucune route vers le préfixe | `show ip route <préfixe>` |
| Ping du LAN OK, WAN KO | Défaut absent ou mal orienté | `show ip route 0.0.0.0` |
| `Request timed out` puis succès | ARP du prochain saut en attente | `show arp` |
| Route statique jamais utilisée | Préfixe plus long existant | `show ip route <préfixe>`, §7.3 |
| Route absente après reboot | Configuration non sauvegardée | `copy running-config startup-config` |

Procédure : `show ip route <destination>` → `show arp` → `ping` → `traceroute <destination>` → `show ip protocols`. `traceroute` affiche les routeurs traversés : un `*` prolongé indique un filtrage ICMP ou une route manquante sur le saut concerné.

## 7.7 Lab Packet Tracer — routage statique et serveur HTTP

**Topologie** : `R1` (G0/0 `192.168.10.1/24`, G0/1 `172.16.1.1/30`) — `R2` (G0/0 `172.16.1.2/30`, G0/1 `192.168.20.1/24`). Un **Packet Tracer Server** `SRV-WEB` est branché sur le LAN de R2 (`192.168.20.80/24`) ; un PC `PC1` est sur le LAN de R1 (`192.168.10.10/24`).

| Équipement | Interface | Adresse | Passerelle |
|---|---|---|---|
| `R1` | G0/0 / G0/1 | `192.168.10.1/24` / `172.16.1.1/30` | — |
| `R2` | G0/0 / G0/1 | `172.16.1.2/30` / `192.168.20.1/24` | — |
| `PC1` | NIC | `192.168.10.10/24` | `192.168.10.1` |
| `SRV-WEB` | NIC | `192.168.20.80/24` | `192.168.20.1` |

**Configuration GUI du serveur** : cliquer `SRV-WEB` → onglet `Desktop` → `IP Configuration` → choisir `Static`, saisir IPv4 `192.168.20.80`, masque `255.255.255.0`, Default Gateway `192.168.20.1`. Puis onglet `Services` → `HTTP` → activer le service `On` et conserver la page `index.html` fournie. Sur `PC1`, même opération en `Desktop → IP Configuration` avec `192.168.10.10` et passerelle `192.168.10.1`.

**Configuration IOS** (sur R1 ; R2 est symétrique avec son propre LAN) :

```bash
enable
configure terminal
hostname R1
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
interface GigabitEthernet0/1
 ip address 172.16.1.1 255.255.255.252
 no shutdown
 exit
ip route 192.168.20.0 255.255.255.0 172.16.1.2
end
copy running-config startup-config
```

Sur R2 : `ip route 192.168.10.0 255.255.255.0 172.16.1.1`. Vérifications attendues :

```bash
show ip route static
traceroute 192.168.20.80
```

Résultats : `S 192.168.20.0/24 [1/0] via 172.16.1.2` sur R1 ; `traceroute` affiche `172.16.1.2` puis `192.168.20.80`. Depuis `PC1`, `Desktop → Web Browser` avec l'URL `http://192.168.20.80` doit afficher la page du serveur : cela prouve que le routage **et** le service HTTP fonctionnent de bout en bout.

⚠️ Dans Packet Tracer, les interfaces sont parfois `FastEthernet0/0` selon le modèle de routeur : vérifier avec `show ip interface brief` et adapter les noms. Pensez à sauvegarder (`copy running-config startup-config`) avant de fermer le fichier `.pkt`.

---

[← 6. Capturer et analyser le trafic](../01-fondamentaux/06-captures.md) · [Sommaire](../README.md) · [8. Routage dynamique : RIP, OSPF, BGP →](08-routage-dynamique.md)
