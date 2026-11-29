[← 9. NAT et translation d'adresses](09-nat.md) · [Sommaire](../README.md) · [11. DHCP : attribution et relais →](11-dhcp.md)

---

# 10. DNS : résolution et serveur Packet Tracer

## 10.1 Hiérarchie et résolution

Le DNS est une base distribuée en arbre. Un nom se lit de droite à gauche : `www.tp.lan.` se termine par la racine `.`, puis `lan`, puis `tp`, puis `www`.

```text
        . (racine)
        ├── lan. (TLD)
        │    └── tp.lan. (zone autoritative)
        └── arpa. → in-addr.arpa. (résolution inverse)
```

Le client envoie une requête **récursive** (bit RD) à son résolveur. Celui-ci effectue des requêtes **itératives** : racine → TLD → serveur autoritatif, en suivant les références `NS` et les enregistrements de *glue* quand le serveur délégué est dans la zone parente. Il met ensuite la réponse en cache.

| Rôle | Définition | Exemple dans le lab |
|---|---|---|
| Stub / récursif | Client ou intermédiaire qui interroge l'arbre et met en cache | `PC1`, routeur avec `ip dns server` |
| Autoritaire | Détient la zone | `SRV-DNS` dans Packet Tracer |

⚠️ Un serveur ouvert en récursion sur Internet sert de relais aux attaques par amplification : limitez `ip dns server` au LAN et filtrez UDP/53 entrant.

## 10.2 Types d'enregistrements

| Type | Rôle | Exemple |
|---|---|---|
| `SOA` | Autorité de zone, serial, refresh, retry, expire, TTL négatif | `@ IN SOA ns1.tp.lan. admin.tp.lan. (2026112901 3600 600 604800 300)` |
| `NS` | Serveurs autoritatifs de la zone | `@ IN NS ns1.tp.lan.` |
| `A` | Nom vers IPv4 | `www IN A 192.168.10.80` |
| `AAAA` | Nom vers IPv6 | `www IN AAAA 2001:db8:10::80` |
| `CNAME` | Alias vers un autre nom | `web IN CNAME www.tp.lan.` |
| `MX` | Serveur mail avec préférence | `@ IN MX 10 mail.tp.lan.` |
| `TXT` | Texte libre (SPF, vérification) | `@ IN TXT "v=spf1 a -all"` |
| `CAA` | Autorisations de certification | `@ IN CAA 0 issue "letsencrypt.org"` |
| `PTR` | Adresse vers nom (inverse) | `80.10.168.192.in-addr.arpa. IN PTR www.tp.lan.` |

Les noms dans un `SOA`, `NS`, `MX`, `CNAME` ou `PTR` se terminent par un point (FQDN). Un `CNAME` ne coexiste pas avec d'autres enregistrements sur le même nom et ne pointe pas vers un autre `CNAME`. Le `RNAME` du SOA encode un e-mail : `admin.tp.lan.` signifie `admin@tp.lan`.

## 10.3 TTL et cache

Le **TTL** est la durée de validité d'une réponse en secondes. Le récursif le décrémente et refait une requête lorsqu'il atteint zéro. Les réponses négatives sont aussi mises en cache, pour la durée du dernier champ du SOA (TTL négatif).

⚠️ Avant une migration, abaissez le TTL à 60–300 s **au moins un ancien TTL à l'avance**, puis remontez-le après la bascule. Un TTL trop long rend une correction invisible pendant des heures ; un TTL à zéro surcharge le serveur autoritatif.

## 10.4 IOS comme client et serveur DNS

```bash
ip name-server 192.168.10.53
ip name-server 1.1.1.1
ip domain-name tp.lan
ip host srv-web 192.168.10.80
ip host srv-dns 192.168.10.53
show hosts
show running-config | include ip name-server
show hosts 192.168.10.80
```

`ip host` crée une entrée **locale** du routeur, prioritaire sur le DNS : pratique pour joindre un équipement de management même si le serveur DNS est tombé. `show hosts` affiche la table locale, le domaine de recherche et les serveurs configurés.

Un routeur IOS peut aussi servir de **serveur DNS local** (récursif/cache) :

```bash
ip dns server
ip dns domain-name tp.lan
ip host www 192.168.10.80
ip host srv-dns 192.168.10.53
show running-config | include ip dns
```

⚠️ `ip dns server` transforme le routeur en résolveur : activez-le seulement sur un routeur de site avec `ip name-server` amont valide, et contrôlez qui peut l'interroger.

## 10.5 DNSSEC (aperçu)

DNSSEC ajoute `DNSKEY` (clé publique), `DS` (empreinte dans le parent), `RRSIG` (signature) et `NSEC`/`NSEC3` (preuve d'absence). Le validateur reconstruit une chaîne de confiance depuis l'ancre de la racine jusqu'à la zone. Il positionne le bit **AD** (*Authenticated Data*) dans sa réponse ; un `SERVFAIL` peut signaler une signature expirée ou une chaîne rompue.

⚠️ La validation dépend de l'horloge locale (chapitre 12) : quelques minutes de dérive suffisent à rejeter des signatures valides. `show ntp status` et `show clock` font donc partie du diagnostic DNSSEC.

## 10.6 Dépannage

| Symptôme | Cause probable | Vérification |
|---|---|---|
| Nom non résolu | `ip name-server` absent ou faux | `show hosts`, `show run \| include name-server` |
| Résolution lente | Serveur amont injoignable | `ping <IP DNS>`, `show hosts` |
| Ancienne IP après correction | TTL en cache | attendre le TTL, vider le cache du client |
| `NXDOMAIN` inattendu | Enregistrement manquant ou TTL négatif | `nslookup` depuis le PC |
| Routeur ne répond pas en DNS | `ip dns server` non activé | `show run \| include ip dns` |

Depuis un PC Packet Tracer, utiliser `Desktop → Command Prompt → nslookup www.tp.lan` : la sortie indique le serveur interrogé et l'adresse retournée. Comparer avec un second `nslookup www.tp.lan 203.0.113.1` permet d'isoler un problème de cache local.

## 10.7 Lab Packet Tracer — DNS autoritaire et client IOS

**Topologie** : `R1` (G0/0 `192.168.10.1/24`) relie le LAN `192.168.10.0/24`. `SRV-DNS` (`192.168.10.53`) héberge la zone `tp.lan`, `SRV-WEB` (`192.168.10.80`) héberge HTTP, et `PC1` (`192.168.10.10`) est le client. Le routeur utilise `SRV-DNS` comme résolveur.

| Équipement | Adresse | Passerelle | Service |
|---|---|---|---|
| `R1` G0/0 | `192.168.10.1/24` | — | client + cache DNS |
| `SRV-DNS` | `192.168.10.53/24` | `192.168.10.1` | DNS (A, CNAME, MX) |
| `SRV-WEB` | `192.168.10.80/24` | `192.168.10.1` | HTTP `On` |
| `PC1` | `192.168.10.10/24` | `192.168.10.1` | `nslookup` |

**GUI du serveur DNS** : cliquer `SRV-DNS` → `Desktop → IP Configuration → Static` et saisir `192.168.10.53`, masque `255.255.255.0`, passerelle `192.168.10.1`. Puis `Services → DNS` : activer `On` ; dans `Resource Records`, cliquer `+` et créer `www.tp.lan` type `A` avec `192.168.10.80` ; créer `web.tp.lan` type `CNAME` cible `www.tp.lan` ; créer `mail.tp.lan` type `A` avec `192.168.10.81` ; ajouter `tp.lan` type `MX` avec `mail.tp.lan` selon les champs proposés par la version de Packet Tracer. ⚠️ Les types disponibles varient selon la version : `SOA` et `NS` sont souvent créés automatiquement avec la zone.

**GUI du serveur web** : `SRV-WEB` → `Desktop → IP Configuration → Static` (`192.168.10.80`, passerelle `192.168.10.1`) ; `Services → HTTP → On`. Sur `PC1`, configurer `192.168.10.10`, passerelle `192.168.10.1`, DNS `192.168.10.53`.

**IOS sur R1** :

```bash
enable
configure terminal
hostname R1
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
ip name-server 192.168.10.53
ip domain-name tp.lan
ip dns server
ip host routeur 192.168.10.1
end
copy running-config startup-config
```

**Vérifications attendues** :

```bash
show hosts
show running-config | include ip name-server
ping www.tp.lan
show hosts www.tp.lan
```

`show hosts` doit lister `routeur → 192.168.10.1`, le domaine `tp.lan` et le serveur `192.168.10.53`. `ping www.tp.lan` doit résoudre vers `192.168.10.80` puis répondre. Sur `PC1`, `nslookup www.tp.lan` affiche `Address: 192.168.10.80` via `Server: 192.168.10.53`, et `Desktop → Web Browser → http://www.tp.lan` affiche la page de `SRV-WEB`. ⚠️ Si `nslookup` échoue, vérifier le champ `DNS Server` de la configuration IP du PC : la passerelle seule ne suffit pas.

---

[← 9. NAT et translation d'adresses](09-nat.md) · [Sommaire](../README.md) · [11. DHCP : attribution et relais →](11-dhcp.md)
