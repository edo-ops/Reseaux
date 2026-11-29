[← 11. DHCP : attribution et relais](11-dhcp.md) · [Sommaire](../README.md) · [13. Sécurité par listes de contrôle d'accès (ACL) →](../03-securite/13-nftables.md)

---

# 12. NTP et synchronisation du temps

## 12.1 Pourquoi synchroniser absolument

Une dérive de quelques minutes suffit à rendre des événements inexploitables :

- **Journaux** : corrélation impossible entre routeurs, serveurs, proxy et SIEM ; les alertes arrivent dans le désordre.
- **Certificats TLS** : un certificat paraît « pas encore valide » ou « expiré » alors qu'il ne l'est pas.
- **LDAP / Kerberos / FreeIPA** : Kerberos tolère en général 5 minutes d'écart maximum, au-delà l'authentification échoue.
- **DNSSEC, TOTP, bases distribuées** : signature, jeton et ordre des transactions dépendent de l'horloge.

L'heure de référence est **UTC**. Le fuseau horaire est un affichage : il ne modifie pas l'horloge interne du routeur. Sur IOS, `clock timezone CET 1` et `clock summer-time CEST recurring` ajustent l'affichage de `show clock`, pas la synchronisation NTP.

## 12.2 Strates et port UDP/123

```text
 strate 0 : horloge de référence (GPS, rubidium) — hors réseau
      │
 strate 1 : serveur directement connecté à la strate 0
      │
 strate 2 : serveur synchronisé sur des strate 1
      │
 strate 3…15 : serveurs suivants ; 16 = non synchronisé
```

Un serveur ne se synchronise pas avec un pair de strate supérieure ou égale à la sienne. NTP fonctionne en **UDP/123** : ⚠️ TCP/123 n'est pas NTP. Les pare-feu doivent autoriser UDP/123 sortant du client et entrant du serveur si celui-ci sert le LAN.

## 12.3 Routeur IOS comme client NTP

```bash
enable
configure terminal
clock timezone CET 1
ntp server 192.168.10.123
ntp server 203.0.113.10 prefer
ntp source GigabitEthernet0/0
end
show ntp status
show ntp associations
```

`prefer` donne la priorité à une source sans exclure les autres ; `ntp source` fixe l'interface source, utile quand le routeur a plusieurs liens et que le pare-feu amont filtre par adresse.

```text
R1# show ntp status
Clock is synchronized, stratum 3, reference is 192.168.10.123
reference time is E9A1B2C3.4D5E6F78 (10:12:43.302 CET Sun Nov 29 2026)
clock offset is 0.21 msec, root delay is 18.44 msec
```

```text
R1# show ntp associations
  address         ref clock       st  when  poll reach  delay  offset  disp
*~192.168.10.123   127.127.1.1      2    42    64   377   1.23    0.21   0.44
 ~203.0.113.10     203.0.113.1      2    61    64   377  18.44   -2.10   1.02
```

Le `*` marque la source sélectionnée, `~` une source candidate, `+` une source acceptable. Une colonne `reach` à `0` indique qu'aucun paquet n'est reçu : filtrage UDP/123, adresse erronée ou serveur arrêté. Le champ `st` donne la strate annoncée.

## 12.4 Routeur IOS comme serveur

```bash
configure terminal
ntp master 3
ntp peer 172.16.1.2
ntp access-group serve-only 10
access-list 10 permit 192.168.10.0 0.0.0.255
end
show ntp status
```

`ntp master 3` force le routeur à annoncer la strate 3, même sans source externe : c'est une **source de dernier recours** pour un site isolé, pas une référence de qualité. ⚠️ Un `ntp master` sans horloge GPS ni source amont propage une heure qui dérive : surveillez `show ntp status` et prévoyez une source externe. `ntp peer` établit une association symétrique entre deux routeurs de même niveau, utile pour la redondance.

## 12.5 PTP : le concept

Le **PTP** (*Precision Time Protocol*, IEEE 1588) vise la précision sub-microseconde par horodatage matériel, contre quelques millisecondes pour NTP. Il repose sur un grandmaster, des horloges *boundary* ou *transparentes*, et les ports UDP/319 et UDP/320.

⚠️ PTP ne remplace pas NTP sur un WAN sans matériel compatible de bout en bout : le routeur IOS continue d'utiliser NTP pour ses journaux et ses certificats.

## 12.6 Dépannage

| Symptôme | Cause probable | Vérification |
|---|---|---|
| `Clock is unsynchronized` | Serveur injoignable ou UDP/123 filtré | `show ntp associations`, `ping <serveur>` |
| `reach` à 0 | ACL, pare-feu, `ntp master` absent | `show ntp associations`, `show access-lists` |
| Strate 16 | Aucune source valide | `show ntp status` |
| Certificats refusés | Dérive trop importante | `show clock`, `show ntp status` |

Procédure : `show clock` → `show ntp status` → `show ntp associations` → `ping <IP du serveur>` → vérification de l'ACL. `clear ntp` puis `ntp server …` permet de repartir d'une association propre. ⚠️ `clock set` règle l'horloge locale immédiatement mais ne remplace pas une source NTP : la dérive reprendra.

## 12.7 Lab Packet Tracer — serveur NTP et clients IOS

**Topologie** : `R1` (G0/0 `192.168.10.1/24`) et `R2` (G0/0 `192.168.20.1/24`) sont reliés par `172.16.12.0/30` (G0/1 des deux routeurs). `SRV-NTP` est sur le LAN de R1 en `192.168.10.123` ; `SRV-WEB` (`192.168.10.80`, HTTP `On`) sert de cible de test. `PC1` est sur le LAN de R2 en `192.168.20.10/24`.

| Équipement | Adresse | Rôle |
|---|---|---|
| `R1` G0/0 / G0/1 | `192.168.10.1/24` / `172.16.12.1/30` | client NTP du serveur |
| `R2` G0/0 / G0/1 | `192.168.20.1/24` / `172.16.12.2/30` | client NTP via R1 |
| `SRV-NTP` | `192.168.10.123/24`, passerelle `192.168.10.1` | serveur NTP GUI |
| `SRV-WEB` | `192.168.10.80/24`, passerelle `192.168.10.1` | HTTP `On` |
| `PC1` | `192.168.20.10/24`, passerelle `192.168.20.1` | client final |

**GUI du serveur NTP** : cliquer `SRV-NTP` → `Desktop → IP Configuration → Static` ; saisir IPv4 `192.168.10.123`, masque `255.255.255.0`, passerelle `192.168.10.1`. Ouvrir l'onglet `Services` → `NTP` → activer `On`. ⚠️ Selon la version de Packet Tracer, le champ `Stratum` est ajustable (choisir `2`) ; laisser la valeur par défaut si le champ est absent. Configurer `SRV-WEB` en `192.168.10.80` avec le service HTTP `On`, et `PC1` en statique `192.168.20.10` avec passerelle `192.168.20.1`.

**IOS sur R1** :

```bash
enable
configure terminal
hostname R1
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
interface GigabitEthernet0/1
 ip address 172.16.12.1 255.255.255.252
 no shutdown
 exit
router ospf 1
 network 172.16.12.0 0.0.0.3 area 0
 network 192.168.10.0 0.0.0.255 area 0
 exit
ntp server 192.168.10.123
ntp master 4
end
```

Sur R2 : configurer ses deux interfaces, le même `router ospf 1` avec `network 172.16.12.0 0.0.0.3 area 0` et `network 192.168.20.0 0.0.0.255 area 0`, puis `ntp server 192.168.10.123` et `ntp server 172.16.12.1`. La route vers `192.168.10.123` est apprise par OSPF (chapitre 8).

**Vérifications attendues** :

```bash
show clock
show ntp status
show ntp associations
```

Sur R1, `show ntp status` doit afficher `Clock is synchronized, stratum 3` (ou 4 selon le `ntp master`) avec `reference is 192.168.10.123` ; `show ntp associations` doit montrer `*` devant `192.168.10.123`. Sur R2, l'association avec `192.168.10.123` doit être sélectionnée, avec `reach 377` après quelques minutes de simulation. Depuis `PC1`, `Desktop → Web Browser → http://192.168.10.80` doit afficher la page du serveur, confirmant que le routage OSPF fonctionne.

⚠️ Packet Tracer simule le tempsNTP avec une horloge interne accélérée : la convergence `reach 377` peut prendre quelques dizaines de secondes. Si `show ntp status` reste `unsynchronized`, vérifier d'abord l'état `On` du service NTP, puis `show ip route 192.168.10.123` sur R2. Sauvegarder les `running-config` et le fichier `.pkt` à la fin du lab.

---

[← 11. DHCP : attribution et relais](11-dhcp.md) · [Sommaire](../README.md) · [13. Sécurité par listes de contrôle d'accès (ACL) →](../03-securite/13-nftables.md)
