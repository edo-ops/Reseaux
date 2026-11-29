# TP-01 — Projet guidé : réseau multisite redondant

## 1. Cahier des charges

Une entreprise possède un site principal A et un site secondaire B. Les postes du site A doivent toujours avoir une passerelle, les deux sites doivent communiquer par un lien privé chiffré, et l'équipe d'exploitation doit recevoir les logs et pouvoir lire les compteurs à distance.

- **E1** — Site A : LAN `192.168.10.0/24`, deux routeurs `R-A1` et `R-A2` derrière `SW-A`, passerelle virtuelle `192.168.10.254` (HSRP groupe 10).
- **E2** — Site B : LAN `192.168.20.0/24` derrière `R-B1` et `SW-B`, passerelle `192.168.20.1`.
- **E3** — Trois liens WAN `/30` passent par le routeur `R-ISP` ; OSPF area 0 annonce les loopbacks et ces liens, jamais les LAN.
- **E4** — Un tunnel GRE primaire relie `R-A1` à `R-B1` (`192.168.100.0/30`) et un tunnel de secours relie `R-A2` à `R-B1` (`192.168.100.4/30`).
- **E5** — Le trafic GRE est protégé par IPsec (AES/SHA, pré-partagé, crypto map sur l'interface WAN).
- **E6** — Le trafic entre `192.168.10.0/24` et `192.168.20.0/24` est **exempt de NAT** ; les autres flux sortent par PAT vers Internet simulé.
- **E7** — `R-ISP` est maître NTP ; les routeurs envoient leurs logs vers `192.168.20.50` et exposent une communauté SNMP en lecture seule.
- **E8** — La recette doit démontrer la bascule HSRP, le chiffrement du tunnel et la supervision, avec des sorties `show` datées.

## 2. Contraintes

- Packet Tracer 8+ et Cisco IOS uniquement ; pas d'émulateur externe ni de script.
- `R-A1`, `R-A2`, `R-B1`, `R-ISP` en routeurs 2911 ; `SW-A` et `SW-B` en 2960 ; PC et serveur génériques.
- Le support IPsec varie selon le modèle de routeur dans Packet Tracer : utiliser des 2911 et vérifier que `crypto map` est accepté avant de passer à la configuration complète.
- Une seule area OSPF (0) ; pas de redistribution dans les LAN ; les routes distantes sont statiques via tunnel.
- La communauté SNMP est `RO-SNMP` en lecture seule, et l'accès VTY est filtré par ACL.
- Aucun `ping` inter-sites ne doit être traduit : `show ip nat translations` doit rester vide pour ce flux.

## 3. Topologie

Le schéma détaillé et le tableau des ports sont dans [topology.md](topology.md).

Matériel : 4 routeurs, 2 switchs, 2 PC, 1 serveur de supervision. Câbles : PC/serveurs vers switchs en straight-through, switchs vers routeurs en straight-through, routeurs vers `R-ISP` en cross-over. Le site B utilise `Gi0/0` pour le LAN et `Gi0/1` pour le WAN ; `R-ISP` utilise `Gi0/0`, `Gi0/1` et `Gi0/2`.

## 4. Étapes de déploiement

### Étape 1 — Préparation

1. Déposer les équipements, câbler selon la topologie, attendre les LEDs vertes.
2. Nommer les équipements et renseigner les `description` d'interface.
3. Renseigner les adresses des PC : `192.168.10.10/24` passerelle `.254` côté A, `192.168.20.10/24` passerelle `.1` côté B.

### Étape 2 — Socle WAN et OSPF

1. Configurer les trois liens `/30` et les quatre loopbacks (`10.0.0.1`, `.2`, `.3`, `.9`).
2. OSPF 1 sur chaque routeur : loopbacks et liens WAN en area 0, `passive-interface default` puis `no passive-interface` sur les liens vers `R-ISP`.
3. Sur `R-ISP`, ajouter `Loopback1 203.0.113.1/32` dans OSPF et activer `ntp master 3`.
4. Vérifier `show ip ospf neighbor` sur les quatre routeurs : tous les voisins doivent être `FULL`.

### Étape 3 — LAN et HSRP

1. Configurer `Gi0/0` de `R-A1` (`.1`) et de `R-A2` (`.2`) avec HSRP version 2, groupe 10, IP `.254`.
2. Priorité 110 sur `R-A1`, 100 sur `R-A2`, `preempt` des deux côtés, `track Gi0/1 30` sur `R-A1`.
3. Vérifier `show standby brief` : `R-A1` est `Active`, `R-A2` est `Standby`.
4. Sur le site B, configurer `Gi0/0` en `192.168.20.1/24` et le serveur de supervision en `192.168.20.50/24`.

### Étape 4 — Tunnels GRE

1. Créer `Tunnel0` sur `R-A1` (`.1`, source `Loopback0`, destination `10.0.0.3`) et sur `R-B1` (`.2`, destination `10.0.0.1`).
2. Créer `Tunnel0` sur `R-A2` (`.5`) et `Tunnel1` sur `R-B1` (`.6`, destination `10.0.0.2`).
3. Routes statiques : `192.168.20.0/24` via `192.168.100.1` sur A1, via `192.168.100.6` sur A2 ; `192.168.10.0/24` via `.1` (AD 10) et `192.168.100.5` (AD 200) sur B1.
4. Vérifier `show interfaces tunnel 0` : l'état doit être `up/up`.

### Étape 5 — IPsec

1. Définir la liste d'intérêt sur chaque routeur : `permit gre host <loopback locale> host <loopback distante>`.
2. Configurer `crypto isakmp policy 10` (AES, SHA, pre-share, group 2) et la clé partagée `CISCO123` pour chaque peer.
3. Définir le `transform-set`, la `crypto map` avec `set peer`, `set transform-set`, `match address`, puis appliquer la map sur `Gi0/1`.
4. Générer du trafic avec `ping 192.168.100.2 source Loopback0` et vérifier `show crypto isakmp sa` puis `show crypto ipsec sa`.

### Étape 6 — NAT exempté et supervision

1. Marquer les LAN en `ip nat inside` et les WAN en `ip nat outside` sur les trois routeurs d'entreprise.
2. Route-map `NAT-EXEMPT` : `deny 10` sur l'ACL inter-sites, `permit 20` sur `permit ip any any`, puis `ip nat inside source route-map NAT-EXEMPT interface Gi0/1 overload`.
3. Configurer `ntp server 10.0.0.9`, `logging host 192.168.20.50`, `logging trap informational` et `snmp-server community RO-SNMP RO`.
4. Sauvegarder les configurations avec `copy running-config startup-config`.

## 5. Commandes `show` du dossier de preuve

```cisco
R-A1# show standby brief
R-A1# show standby
R-A1# show ip ospf neighbor
R-A1# show interfaces tunnel 0
R-A1# show crypto isakmp sa
R-A1# show crypto ipsec sa
R-A1# show ip nat translations
R-A1# show ntp status
R-A1# show logging
R-B1# show ip route static
R-ISP# show ntp associations
```

## 6. Tests d'acceptation

| ID | Test | Résultat attendu |
|---|---|---|
| T1 | `show ip ospf neighbor` sur les 4 routeurs | Voisins `FULL` via R-ISP |
| T2 | `show standby brief` sur R-A1 et R-A2 | `.254` actif sur A1, standby sur A2 |
| T3 | Ping de `.254` depuis PC-A | Réponse, quelle que soit la bascule |
| T4 | `shutdown` de `Gi0/1` sur R-A1 puis `show standby brief` | R-A2 devient actif en moins de 10 s |
| T5 | `no shutdown` sur `Gi0/1` de R-A1 | Reprise du rôle actif après `preempt` |
| T6 | Ping `192.168.20.10` depuis PC-A | Réponse via Tunnel0 |
| T7 | `show crypto isakmp sa` | État `QM_IDLE` avec `10.0.0.3` |
| T8 | `show crypto ipsec sa` | Compteurs `encaps` et `decaps` supérieurs à zéro |
| T9 | `show ip nat translations` pendant le ping inter-sites | Aucune traduction pour `192.168.10.x → 192.168.20.x` |
| T10 | Ping `203.0.113.1` depuis PC-A | Réponse avec PAT sur `Gi0/1` |
| T11 | `show ntp status` sur R-A1 et R-B1 | `Clock is synchronized` |
| T12 | `show logging` après un `shutdown` | Message d'interface down horodaté, visible sur le serveur PT |

## 7. Livrables

1. Le `.pkt` complet nommé `P29-Nom-Prenom.pkt`, sauvegardé après la bascule.
2. Le plan d'adressage ([addressing.md](addressing.md) complété) et la topologie annotée.
3. Les quatre `running-config` commentés fournis dans [running-config.txt](configurations/running-config.txt).
4. Les douze sorties de preuve T1 à T12 dans un fichier de recette.
5. Une note de synthèse expliquant pourquoi les LAN ne sont pas annoncés dans OSPF et comment la bascule a été vérifiée.

⚠️ Ne pas faire le test T4 avant d'avoir validé T1 à T3 : une panne de OSPF rendrait l'interprétation de la bascule impossible.

![Topologie du lab — vue d'ensemble](topology.png)

*Schéma Mermaid détaillé : [topology.md](topology.md).*

