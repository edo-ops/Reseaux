[← 8. Routage dynamique : RIP, OSPF, BGP](08-routage-dynamique.md) · [Sommaire](../README.md) · [10. DNS : résolution et serveur Packet Tracer →](10-dns.md)

---

# 9. NAT et translation d'adresses

## 9.1 SNAT, DNAT et PAT

Le NAT traduit les adresses (et souvent les ports) dans les en-têtes IP. Cisco IOS conserve une table de **traductions** qui associe l'adresse interne à l'adresse globale, dans les deux sens.

| Fonction | IOS | Champ modifié | Usage |
|---|---|---|---|
| SNAT statique | `ip nat inside source static` | Source | Serveur interne avec IP publique fixe |
| PAT (overload) | `ip nat inside source list … interface … overload` | Source + port | LAN entier derrière une IP WAN |
| DNAT | `ip nat inside source static tcp` | Destination + port | Publier HTTP/HTTPS interne |

La **PAT** (*Port Address Translation*) ajoute le port source à la traduction : des centaines de postes peuvent partager une seule adresse publique, chaque flux étant distingué par son port traduit.

## 9.2 Configuration IOS pas à pas

Étape 1 : désigner les interfaces. Le trafic qui **entre** par une interface `ip nat inside` et **sort** par une interface `ip nat outside` est traduit.

```bash
configure terminal
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 ip nat inside
 no shutdown
 exit
interface GigabitEthernet0/1
 ip address 203.0.113.1 255.255.255.0
 ip nat outside
 no shutdown
 exit
```

Étape 2 : définir le trafic à traduire puis la règle. La `access-list standard` sélectionne les sources internes.

```bash
access-list 1 permit 192.168.10.0 0.0.0.255
ip nat inside source list 1 interface GigabitEthernet0/1 overload
```

Étape 3 : publier un serveur interne (ici HTTP) avec une traduction statique *extendable*, ce qui autorise plusieurs services sur la même IP globale.

```bash
ip nat inside source static tcp 192.168.10.80 80 203.0.113.1 80 extendable
```

⚠️ N'oubliez pas la route par défaut vers le FAI (`ip route 0.0.0.0 0.0.0.0 203.0.113.254`) : NAT et routage sont deux fonctions distinctes. Sur un routeur mal configuré, le NAT est correct mais les paquets n'ont aucune sortie.

## 9.3 Vérifier et entretenir la table

```bash
show ip nat translations
show ip nat statistics
debug ip nat
```

```text
R1# show ip nat translations
Pro  Inside global     Inside local       Outside local      Outside global
tcp  203.0.113.1:80    192.168.10.80:80   ---                ---
tcp  203.0.113.1:1024  192.168.10.10:1035 198.51.100.8:80    198.51.100.8:80
```

`Inside local` = adresse réelle du poste, `Inside global` = adresse vue de l'extérieur. `show ip nat statistics` indique le nombre de traductions actives, les règles configurées et les compteurs de hits/misses. `clear ip nat translation *` vide la table : utile après une modification de règle, mais il coupe les sessions en cours.

## 9.4 Hairpin NAT (NAT loopback)

Un client du LAN qui accède à l'IP publique du routeur est DNATé vers le serveur du **même** LAN. Sans précaution, le serveur répond directement au client avec sa propre adresse : le client rejette une réponse dont la source ne correspond pas à l'IP appelée. Le principe est de traduire aussi la **destination** des paquets internes et de faire repasser la réponse par le routeur.

```bash
access-list 10 permit host 203.0.113.1
ip nat pool WEB-INT 192.168.10.80 192.168.10.80 netmask 255.255.255.0
ip nat inside destination list 10 pool WEB-INT
ip nat inside source list 1 interface GigabitEthernet0/1 overload
```

⚠️ Le support de `ip nat inside destination` et du hairpin dépend de la version d'IOS et du modèle : Packet Tracer ne le reproduit pas fidèlement. En production, préférez un DNS *split-horizon* (le nom local résout vers l'IP privée) : c'est plus simple, plus sûr et plus performant.

## 9.5 Limites, timeouts et journalisation

```bash
ip nat translation timeout 86400
ip nat translation max-entries 10000
show logging
```

La table NAT est **stateful** : un redémarrage du routeur efface les traductions et coupe les sessions TCP. Les ports disponibles sont finis (environ 64 000 par couple adresse globale/destination/protocole) : un test de charge ou un *scan* peut saturer la table. Les protocoles qui transportent des adresses dans leur charge utile (FTP actif, SIP, H.323) nécessitent un ALG ; désactivez-le si vous utilisez un proxy applicatif (`no ip nat service sip udp 5060`).

```bash
ip nat log translations syslog
logging 192.168.10.50
```

⚠️ La journalisation de **toutes** les traductions produit un volume énorme et expose les adresses des utilisateurs : ne l'activez que pour un diagnostic ciblé, avec rotation et conservation limitée. `debug ip nat` est encore plus verbeux : à utiliser quelques secondes seulement.

## 9.6 Dépannage

| Symptôme | Cause probable | Vérification |
|---|---|---|
| Aucune traduction créée | `ip nat inside` ou `outside` manquant | `show run \| include ip nat` |
| LAN ne sort pas | Route par défaut absente | `show ip route 0.0.0.0` |
| Port publié injoignable | ACL ou `static tcp` erroné | `show ip nat translations` |
| `NAT: table is full` | `max-entries` atteint ou flood | `show ip nat statistics` |

Méthode : `show ip nat statistics` → `show ip nat translations` → `show ip route` → `debug ip nat` ciblé → `clear ip nat translation *` puis nouveau test. Une règle modifiée ne s'applique pas aux traductions déjà installées.

## 9.7 Lab Packet Tracer — PAT et publication HTTP

**Topologie** : `R1` (G0/0 LAN `192.168.10.1/24`, G0/1 WAN `203.0.113.1/24`) — `R-ISP` (G0/0 `203.0.113.254/24`). Sur le LAN : `PC1` (`192.168.10.10`) et le **Packet Tracer Server** `SRV-WEB` (`192.168.10.80`). Sur le WAN, un second serveur `SRV-EXT` (`203.0.113.80`) simule Internet.

| Équipement | Adresse | Passerelle | Rôle |
|---|---|---|---|
| `R1` G0/0 / G0/1 | `192.168.10.1` / `203.0.113.1` | — | NAT + route par défaut |
| `PC1` | `192.168.10.10/24` | `192.168.10.1` | Client interne |
| `SRV-WEB` | `192.168.10.80/24` | `192.168.10.1` | HTTP publié |

**GUI des serveurs** : sur `SRV-WEB`, `Desktop → IP Configuration → Static` : `192.168.10.80`, masque `255.255.255.0`, passerelle `192.168.10.1` ; puis `Services → HTTP → On` (laisser `index.html`). Sur `SRV-EXT`, même opération avec `203.0.113.80`, passerelle `203.0.113.254` ; ce serveur sert de client externe via `Desktop → Web Browser`.

**IOS sur R1** :

```bash
configure terminal
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 ip nat inside
 no shutdown
 exit
interface GigabitEthernet0/1
 ip address 203.0.113.1 255.255.255.0
 ip nat outside
 no shutdown
 exit
ip route 0.0.0.0 0.0.0.0 203.0.113.254
access-list 1 permit 192.168.10.0 0.0.0.255
ip nat inside source list 1 interface GigabitEthernet0/1 overload
ip nat inside source static tcp 192.168.10.80 80 203.0.113.1 80 extendable
```

**Vérifications attendues** : `show ip nat inside source` détaille la règle ; après un `ping 203.0.113.80` depuis `PC1`, `show ip nat translations` doit contenir une ligne ICMP avec `Inside local 192.168.10.10` et `Inside global 203.0.113.1`. Depuis `SRV-EXT`, ouvrir `http://203.0.113.1` dans le navigateur doit afficher la page de `SRV-WEB` : c'est le DNAT statique. `show ip nat statistics` doit afficher des `hits` croissants.

⚠️ Packet Tracer met parfois plusieurs secondes à rafraîchir la table NAT : patienter ou lancer un second ping avant de conclure à une panne. Vérifier aussi que le service HTTP est bien `On` sur `SRV-WEB` et que le masque de `PC1` est correct.

---

[← 8. Routage dynamique : RIP, OSPF, BGP](08-routage-dynamique.md) · [Sommaire](../README.md) · [10. DNS : résolution et serveur Packet Tracer →](10-dns.md)
