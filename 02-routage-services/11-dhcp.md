[← 10. DNS : résolution et serveur Packet Tracer](10-dns.md) · [Sommaire](../README.md) · [12. NTP et synchronisation du temps →](12-ntp.md)

---

# 11. DHCP : attribution et relais

## 11.1 DORA : le dialogue d'attribution

DHCP (UDP/67 serveur, UDP/68 client) fournit l'adresse IP et les paramètres réseau. Le séquencement est résumé par **DORA**.

```text
 client 0.0.0.0:68                serveur DHCP
   |--- DHCPDISCOVER (broadcast) ---------->|
   |<-- DHCPOFFER (IP, masque, options) ----|
   |--- DHCPREQUEST (broadcast, option 54)-|
   |<-- DHCPACK (ou DHCPNAK) --------------|
```

Le client choisit une offre parmi plusieurs (option **54**, identifiant serveur). Le bail est une location temporaire : `DHCPRELEASE` peut y mettre fin, mais rien n'oblige le client à l'envoyer. À T1 (50 % du bail), le client renouvelle en unicast ; à T2 (87,5 %), en broadcast. D'où l'importance de surveiller `show ip dhcp binding`.

## 11.2 Options essentielles

| Option | Nom | Rôle | Commande IOS dans le pool |
|---|---|---|---|
| 3 | Router | Passerelle par défaut | `default-router` |
| 6 | Domain Name Server | Serveurs DNS | `dns-server` |
| 15 | Domain Name | Suffixe de recherche | `domain-name` |
| 42 | NTP Servers | Synchronisation de l'heure | `ntp-server` |
| 51 | Lease Time | Durée du bail | `lease` |
| 54 | Server Identifier | Serveur choisi | — |

⚠️ Une erreur sur l'option 3 donne des clients qui obtiennent une IP mais ne sortent pas du LAN ; une erreur sur l'option 6 donne des noms qui ne résolvent pas alors que le ping par IP fonctionne.

## 11.3 Serveur DHCP sur routeur IOS

Étape 1 : exclure les adresses réservées aux infrastructures (passerelle, serveurs, imprimantes).

```bash
enable
configure terminal
ip dhcp excluded-address 192.168.10.1 192.168.10.20
```

Étape 2 : créer le pool et ses options. Le masque `255.255.255.0` correspond à `network 192.168.10.0`.

```bash
ip dhcp pool LAN-10
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.10.53 1.1.1.1
 ntp-server 192.168.10.123
 lease 0 12 0
 exit
```

`lease 0 12 0` signifie 0 jour, 12 heures, 0 minute. Une réservation (adresse fixe par MAC) se crée dans un pool dédié :

```bash
ip dhcp pool SRV-WEB
 host 192.168.10.80 255.255.255.0
 client-identifier 0100.1122.3344.55
 default-router 192.168.10.1
```

⚠️ Le préfixe `01` du `client-identifier` indique un type d'identifiant Ethernet ; utilisez `hardware-address 0011.2233.4455` si le client envoie son adresse MAC plutôt qu'un DUID Client Identifier. Une réservation n'empêche pas l'usurpation de MAC : ce n'est pas une sécurité.

## 11.4 Agent relais

Le DHCP utilise des broadcasts, qui ne traversent pas un routeur. Sur chaque segment sans serveur local, configurez un relais : il ajoute l'adresse de l'interface d'entrée dans le champ `giaddr`, puis transmet la requête en unicast au serveur.

```text
 client VLAN 20 ─broadcast─> R1 (giaddr = 192.168.20.1)
                              │ unicast UDP/67
                              ▼
                     serveur DHCP 192.168.10.1
                     → plage 192.168.20.0/24
```

```bash
interface GigabitEthernet0/1
 ip address 192.168.20.1 255.255.255.0
 ip helper-address 192.168.10.1
 no shutdown
```

Le serveur doit posséder un `ip dhcp pool` pour **chaque** sous-réseau desservi, y compris ceux auxquels il n'est pas connecté. `ip helper-address` relaie aussi d'autres services UDP (TFTP, DNS, NTP) : ⚠️ filtrez ou désactivez les helpers inutiles avec `no ip helper-address` pour éviter les requêtes parasite.

## 11.5 Baux et vérification

```bash
show ip dhcp pool
show ip dhcp binding
```

```text
R1# show ip dhcp binding
Bindings from all pools not associated with VRF:
IP address          Client-ID/              Lease expiration        Type
                    Hardware address/
                    User name
192.168.10.11       0100.0c29.1a2b.34       Nov 29 2026 09:14 AM    Automatic
192.168.10.80       0100.1122.3344.55       Nov 29 2026 21:02 AM    Automatic
```

`show ip dhcp pool` affiche la plage, le nombre d'adresses louées et les options ; `show ip dhcp binding` liste les baux actifs ; `show ip dhcp conflict` révèle les adresses détectées en doublon par ICMP probe. ⚠️ Sur un routeur IOS, l'état des baux est conservé en mémoire : ne comptez pas dessus après un rechargement et sauvegardez la configuration. Purgez une entrée obsolète avec `clear ip dhcp binding *` puis laissez le client renouveler.

## 11.6 DHCPv4, DHCPv6 et rogue DHCP

| Aspect | DHCPv4 | DHCPv6 |
|---|---|---|
| Attribution | Adresse obligatoire | Optionnelle (SLAAC possible) |
| Relais | `giaddr` | Relay-Forward / Relay-Reply |
| Commande IOS | `ip dhcp pool` | `ipv6 dhcp pool` |

En IPv6, les hôtes construisent souvent leur adresse eux-mêmes par SLAAC à partir des Router Advertisements ; DHCPv6 fournit alors les options (DNS, NTP) en mode *stateless*. Les bits `M` (managed) et `O` (other) des RA déterminent le comportement.

⚠️ Un **rogue DHCP** peut annoncer une passerelle et un DNS contrôlés par un attaquant : MITM immédiat. Défenses : DHCP snooping sur les switches (seul le port vers le serveur est *trusted*), 802.1X, port-security, et sur le routeur un filtre qui refuse UDP/67 sur l'interface WAN. Surveillez les baux inattendus dans `show ip dhcp binding`.

## 11.7 Lab Packet Tracer — serveur DHCP et relais

**Topologie** : `R1` (G0/0 `192.168.10.1/24`, G0/1 `172.16.1.1/30`) — `R2` (G0/0 `172.16.1.2/30`, G0/1 `192.168.20.1/24`). Le **Packet Tracer Server** `SRV-DHCP` est sur le LAN de R1 en `192.168.10.53` et fournit le DHCP pour les **deux** LAN via `ip helper-address` sur R2. `PC1` (LAN 10) et `PC2` (LAN 20) sont en DHCP.

| Équipement | Adresse | Rôle |
|---|---|---|
| `R1` G0/0 / G0/1 | `192.168.10.1/24` / `172.16.1.1/30` | serveur DHCP IOS + lien |
| `R2` G0/0 / G0/1 | `172.16.1.2/30` / `192.168.20.1/24` | relais |
| `PC1`, `PC2` | DHCP | clients |

**GUI du serveur DHCP** : cliquer `SRV-DHCP` → `Desktop → IP Configuration → Static` et saisir `192.168.10.53`, masque `255.255.255.0`, passerelle `192.168.10.1`. Puis `Services → DHCP` : mettre `On` ; dans la zone `Pool Name`, taper `LAN10`, puis renseigner `Default Gateway = 192.168.10.1`, `DNS Server = 192.168.10.53`, `Start IP Address = 192.168.10.100`, `Subnet Mask = 255.255.255.0`, `Maximum Number of Users = 50`, `Lease Time = 12` heures. Cliquer `+` (ou `Save`) pour enregistrer la plage. Créer un second pool `LAN20` avec `Default Gateway = 192.168.20.1`, `Start IP = 192.168.20.100`, même masque : c'est nécessaire car le relais transmet le `giaddr` `192.168.20.1`. Sur `SRV-WEB`, configurer l'IP statique `192.168.10.80` et activer `Services → HTTP → On`.

Sur les PC : `Desktop → IP Configuration → DHCP` (au lieu de `Static`). Après quelques secondes, l'adresse et la passerelle doivent apparaître.

**IOS du relais (R2)**, depuis `configure terminal` :

```bash
interface GigabitEthernet0/1
 ip address 192.168.20.1 255.255.255.0
 ip helper-address 192.168.10.53
 no shutdown
```

**Vérifications attendues** : sur les PC, `Desktop → Command Prompt → ipconfig /all` affiche une IP dans `192.168.10.x` pour `PC1` et `192.168.20.x` pour `PC2`, passerelles respectives `192.168.10.1` et `192.168.20.1`, DNS `192.168.10.53`. Depuis `PC2`, `Desktop → Web Browser → http://192.168.10.80` doit afficher la page de `SRV-WEB`, ce qui valide le relais **et** le routage. Sur R1, la version « serveur IOS » du lab remplace le GUI : `show ip dhcp pool` et `show ip dhcp binding` doivent afficher les deux pools et les baux.

⚠️ Packet Tracer demande parfois d'attendre une dizaine de secondes ou de rebrancher le câble du PC pour relancer le DORA. Si l'adresse obtenue est `169.254.x.x` (APIPA), le serveur n'a pas répondu : vérifier `On` dans le service DHCP, le nom du pool et le `ip helper-address`.

---

[← 10. DNS : résolution et serveur Packet Tracer](10-dns.md) · [Sommaire](../README.md) · [12. NTP et synchronisation du temps →](12-ntp.md)
