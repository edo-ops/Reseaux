# TP-01 — Projet final autonome : SI réseau d'entreprise

## 1. Cahier des charges

Le groupe `Entreprise.local` exploite un siège et une agence. Le siège compte trois populations : la direction (VLAN 10), l'administration (VLAN 20) et les serveurs en DMZ (VLAN 30). L'agence utilise le VLAN 40. Le SI doit être fonctionnel, sécurisé, supervisé et auditable.

- **E1** — Le siège utilise un seul routeur relié au switch par un trunk 802.1Q ; les VLAN 10, 20 et 30 ont leur passerelle sur ce routeur.
- **E2** — La direction reçoit ses adresses par DHCP IOS avec DNS `192.168.30.53` et suffixe `entreprise.local` ; l'agence a son propre pool DHCP IOS.
- **E3** — Le DNS et le site HTTP interne sont hébergés sur des serveurs Packet Tracer de la DMZ (`192.168.30.53` et `192.168.30.80`).
- **E4** — La direction peut joindre la DMZ et Internet simulé, mais **ne peut en aucun cas** joindre le VLAN 20.
- **E5** — Seules les adresses du VLAN 20 peuvent administrer les routeurs en SSH ; l'accès VTY est filtré.
- **E6** — Le siège et l'agence communiquent par un tunnel GRE chiffré IPsec entre loopbacks ; ce trafic est exclu du NAT.
- **E7** — OSPF area 0 annonce les loopbacks et les liens WAN, jamais les LAN ; les routes LAN distantes passent par le tunnel.
- **E8** — Le PAT autorise uniquement les VLAN 10 et 40 vers `203.0.113.1` ; la DMZ et l'administration ne sortent pas.
- **E9** — Les routeurs envoient leurs logs vers `192.168.20.50`, exposent une communauté SNMP en lecture seule et se synchronisent sur `10.0.0.9`.
- **E10** — Le livrable comprend un audit basé sur `show running-config`, `show ip route` et `show access-lists`, un rapport et une soutenance.

## 2. Contraintes et règles du projet final

- Cisco Packet Tracer 8+ et Cisco IOS uniquement ; aucun outil externe, aucun script.
- Routeurs 2911, switchs 2960, PC et serveurs génériques fournis par Packet Tracer.
- **Aucune procédure pas-à-pas** : vous concevez, configurez et dépannez sans guide de commandes. Les fichiers de ce chapitre donnent les exigences, les attendus d'audit et les critères d'évaluation.
- Une seule area OSPF (0) ; une seule clé IPsec pré-partagée ; un seul serveur NTP maître.
- Adresses `.1` à `.99` réservées dans les VLAN avec pool DHCP ; serveurs et administration en statique.
- Toute déviation du plan d'adressage doit être justifiée dans le rapport et répercutée dans la documentation.
- Les configurations doivent être commentées avec `!` et accompagnées de `description` d'interface.

## 3. Topologie et ressources

Le schéma, les ports et les adresses de référence sont dans [topology.md](topology.md) et [addressing.md](addressing.md). Ces documents sont des **propositions de cadrage** : l'étudiant peut les modifier si le rapport justifie le changement.

Équipements attendus : `R-SIEGE`, `R-AGENCE`, `R-ISP` (2911), `SW-CORE`, `SW-AG` (2960), trois serveurs PT (DNS, HTTP, supervision) et trois PC (direction, administration, agence).

⚠️ Le fichier [running-config.txt](configurations/running-config.txt) contient une configuration de référence **à ne consulter qu'après le rendu**, pour comparer votre audit. Le consulter avant le déploiement annule l'objectif d'autonomie du projet final.

## 4. Jalons de déploiement

### Jalon A — Cadrage

Reformuler les dix exigences en tableau « source, destination, protocole, décision, preuve ». Valider ce tableau avant tout clic dans Packet Tracer.

### Jalon B — Conception

Dessiner la topologie, choisir les sous-réseaux, répartir les rôles d'interface, décider des ACL et de la route-map de NAT. Vérifier l'absence de recouvrement d'adresses et de VLAN oublié.

### Jalon C — Déploiement

Câbler, créer les VLAN et les trunks, configurer les sous-interfaces, les pools DHCP, les services PT, OSPF, le tunnel GRE/IPsec, le NAT, les ACL et la supervision. Sauvegarder les configurations.

### Jalon D — Recette

Exécuter les tests d'acceptation ci-dessous, noter les sorties brutes, corriger une cause à la fois, puis refaire le test exactement dans les mêmes conditions.

### Jalon E — Audit et rapport

Lire les configurations avec les commandes d'audit, identifier les écarts par rapport au cahier des charges, classer les risques et rédiger les recommandations.

## 5. Commandes d'audit et de recette

```cisco
R-SIEGE# show ip interface brief
R-SIEGE# show running-config
R-SIEGE# show ip route
R-SIEGE# show ip route static
R-SIEGE# show ip ospf neighbor
R-SIEGE# show access-lists
R-SIEGE# show ip nat translations
R-SIEGE# show crypto isakmp sa
R-SIEGE# show crypto ipsec sa
R-SIEGE# show ip dhcp binding
R-SIEGE# show logging
R-SIEGE# show ntp status
SW-CORE# show vlan brief
SW-CORE# show interfaces trunk
```

## 6. Tests d'acceptation

| ID | Source | Action | Résultat attendu |
|---|---|---|---|
| T1 | SW-CORE | `show vlan brief` et `show interfaces trunk` | VLAN 10, 20, 30 et trunk actif vers R-SIEGE |
| T2 | PC direction | DHCP puis `ping 192.168.10.1` | Adresse `.100` ou plus, passerelle joignable |
| T3 | PC direction | `nslookup www.entreprise.local` | Résolution vers `192.168.30.80` |
| T4 | PC direction | HTTP vers `www.entreprise.local` | Page du serveur DMZ affichée |
| T5 | PC direction | `ping 192.168.20.10` | Échec, compteur ACL 110 incrémenté |
| T6 | PC administration | SSH vers `192.168.10.1` | Connexion acceptée |
| T7 | PC direction | SSH vers `192.168.10.1` | Connexion refusée par l'ACL 130 |
| T8 | PC agence | `ping 192.168.10.100` | Réponse via Tunnel0 |
| T9 | R-SIEGE | `show crypto ipsec sa` pendant T8 | `encaps` et `decaps` supérieurs à zéro |
| T10 | R-SIEGE | `show ip nat translations` pendant T8 | Aucune traduction pour le flux inter-sites |
| T11 | PC agence | HTTP vers `http://203.0.113.1` | Réponse avec PAT sur `Gi0/1` |
| T12 | R-SIEGE | `show ip route` | Routes LAN distantes via tunnel, WAN via OSPF |
| T13 | R-SIEGE | `show ntp status` et `show logging` | Horloge synchronisée, logs horodatés |
| T14 | R-SIEGE | `show startup-config` après rechargement | Configuration complète restaurée |

## 7. Livrables

1. Le fichier `.pkt` nommé `P30-Nom-Prenom.pkt`.
2. Le cahier des charges annoté avec la matrice des flux et le plan d'adressage définitif.
3. Les configurations IOS commentées des cinq équipements, issues de `show running-config`.
4. Le tableau de recette T1 à T14 avec sorties brutes datées.
5. Le rapport d'audit : écarts constatés, gravité, recommandations, limites de l'Internet simulé dans Packet Tracer.
6. Le support de soutenance (une page maximum) avec trois décisions techniques à défendre.

⚠️ Un rapport qui se contente de dire « tout fonctionne » sans sortie `show` et sans test négatif est considéré comme incomplet, même si le réseau est opérationnel.
