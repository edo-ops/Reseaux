# TP-01 — Projet guidé : réseau d'entreprise complet

## 1. Cahier des charges

La société `Entreprise.local` occupe un site unique. Le direction demande un réseau capable d'accueillir deux populations et de sortir vers un Internet simulé avec une seule adresse publique.

- **Exigence E1** — Deux VLAN : 10 « Utilisateurs » et 20 « Invites », isolés en couche 2.
- **Exigence E2** — Les deux VLAN doivent communiquer entre eux via le routeur, sauf règle explicitement interdite (E6).
- **Exigence E3** — Les postes reçoivent automatiquement adresse, passerelle, DNS et suffixe `entreprise.local`.
- **Exigence E4** — Un serveur PT assure le DNS (`192.168.10.53`) et un serveur PT héberge un site HTTP interne (`192.168.10.80`).
- **Exigence E5** — Le routeur et le routeur ISP échangent des routes OSPF dans l'area 0 ; le routeur d'entreprise distribue la route par défaut.
- **Exigence E6** — Les postes du VLAN 20 ne peuvent pas accéder au serveur HTTP interne en TCP/80 ; tout le reste reste permis.
- **Exigence E7** — Les deux VLAN peuvent sortir vers `203.0.113.1` par PAT sur l'interface WAN.
- **Exigence E8** — Le projet est livré avec une topologie, un plan d'adressage, des configurations commentées et un compte rendu de recette.

## 2. Contraintes

- Cisco Packet Tracer 8+ et Cisco IOS uniquement : aucun outil externe, aucun script.
- Une seule interface physique relie le routeur au switch : le trunk 802.1Q est obligatoire.
- Une seule adresse publique disponible : `10.0.0.1/30` sur le lien entreprise-ISP ; PAT obligatoire.
- Le serveur DNS et le serveur HTTP sont des serveurs génériques Packet Tracer configurés dans l'onglet `Services`.
- Les adresses `.1` à `.99` sont réservées dans chaque VLAN ; le DHCP ne distribue qu'à partir de `.100`.
- `copy running-config startup-config` est obligatoire avant la remise.

## 3. Topologie Packet Tracer

Reportez-vous à [topology.md](topology.md) pour le schéma et le tableau des équipements.

Matériel à déposer : `R1` (2911), `R-ISP` (2911), `SW1` (2960), `PC1`, `PC2`, `Serveur-DNS`, `Serveur-HTTP`. Câbles : `Copper Straight-Through` entre PC/serveurs et switch, `Copper Cross-Over` (ou straight-through avec auto-MDIX) entre `SW1 Gi0/1` et `R1 Gi0/0`, et entre les deux routeurs.

## 4. Étapes de déploiement

### Étape 1 — Câblage et nommage

1. Respecter les ports du tableau de topologie.
2. Attendre les LEDs vertes ; noter tout port restant orange (`show interfaces status` sur SW1).
3. Donner les noms d'hôte `R1`, `R-ISP`, `SW1`.

### Étape 2 — Couche 2 sur SW1

1. Créer `vlan 10` nommée `Utilisateurs` et `vlan 20` nommée `Invites`.
2. Configurer `Gi0/1` en trunk avec `switchport trunk allowed vlan 10,20`.
3. Configurer `Fa0/1` et `Fa0/3`/`Fa0/4` en accès VLAN 10, `Fa0/2` en accès VLAN 20.
4. Ajouter `spanning-tree portfast` sur les ports d'accès uniquement.

### Étape 3 — Routeur d'entreprise

1. Activer `Gi0/0` sans adresse IP, créer `Gi0/0.10` et `Gi0/0.20` avec `encapsulation dot1Q`.
2. Activer `Gi0/1` en `10.0.0.1/30` et vérifier la connectivité avec `R-ISP`.
3. Marquer les sous-interfaces en `ip nat inside`, `Gi0/1` en `ip nat outside`.

### Étape 4 — Services d'adressage et de noms

1. Exclure `.1` à `.99` dans les deux VLAN, créer les pools `VLAN10` et `VLAN20`.
2. Passer `dns-server 192.168.10.53` dans les deux pools.
3. Configurer le serveur DNS PT : service DNS actif, entrée `www.entreprise.local` → `192.168.10.80`.
4. Configurer le serveur HTTP PT : service HTTP actif, page d'accueil personnalisée.
5. Passer les PC en DHCP et vérifier l'obtention d'une adresse.

### Étape 5 — Routage et traduction

1. OSPF 1 avec `router-id 1.1.1.1`, réseaux LAN en `passive-interface`, area 0 sur le lien WAN.
2. Route par défaut vers `10.0.0.2` et `default-information originate`.
3. ACL standard 1 listant les deux LAN ; `ip nat inside source list 1 interface GigabitEthernet0/1 overload`.
4. Sur `R-ISP` : `Gi0/0` en `10.0.0.2/30`, `Loopback1` en `203.0.113.1/32`, OSPF 1 annonçant ces deux réseaux.

### Étape 6 — Sécurité

1. Créer l'ACL étendue 101 : refus TCP `192.168.20.0/24` vers `host 192.168.10.80 eq 80`, puis `permit ip any any`.
2. Appliquer `ip access-group 101 out` sur `Gi0/0.20`.
3. Vérifier les compteurs avec `show access-lists 101` après chaque test.

### Étape 7 — Sauvegarde

1. `copy running-config startup-config` sur `R1`, `R-ISP` et `SW1`.
2. Fermer et rouvrir Packet Tracer, recharger le `.pkt`, refaire un test de recette : la configuration doit avoir survécu.

## 5. Commandes `show` à exploiter

```cisco
SW1# show vlan brief
SW1# show interfaces trunk
SW1# show interfaces status
R1# show ip interface brief
R1# show ip dhcp pool
R1# show ip dhcp binding
R1# show ip route
R1# show ip ospf neighbor
R1# show ip nat translations
R1# show ip nat statistics
R1# show access-lists 101
R1# show running-config
R-ISP# show ip route ospf
```

## 6. Tests d'acceptation

| ID | Test depuis | Action | Résultat attendu |
|---|---|---|---|
| T1 | SW1 | `show vlan brief` | VLAN 10 et 20 présents, ports dans le bon VLAN |
| T2 | SW1 | `show interfaces trunk` | `Gi0/1` trunk, VLAN 10 et 20 autorisés |
| T3 | PC1 | `ping 192.168.20.100` (PC2 en DHCP) | Réponse, inter-VLAN fonctionnel |
| T4 | PC1 | `ping 192.168.10.53` puis `nslookup www.entreprise.local` | Réponse et résolution vers `.80` |
| T5 | PC1 | Client HTTP vers `http://www.entreprise.local` | Page du serveur interne affichée |
| T6 | PC2 | Client HTTP vers `http://192.168.10.80` | Échec, compteur ACL 101 qui augmente |
| T7 | PC2 | `ping 192.168.20.1` puis `ping 192.168.10.1` | Passerelle OK, inter-VLAN OK |
| T8 | PC1 | Client HTTP vers `http://203.0.113.1` | Page du routeur ISP, traduction visible |
| T9 | R1 | `show ip nat translations` | Entrée PAT avec l'adresse IP WAN `10.0.0.1` |
| T10 | R-ISP | `show ip route ospf` | Routes `192.168.10.0/24` et `192.168.20.0/24` apprises |

Une seule ligne de la colonne « Action » est à exécuter à la fois. Noter l'heure, la commande et la sortie brute dans le rapport.

## 7. Livrables

1. Le fichier `.pkt` nommé `P28-Nom-Prenom.pkt`.
2. Le tableau d'adressage complété ([addressing.md](addressing.md) utilisé comme modèle).
3. Les trois `show running-config` copiés et commentés dans [running-config.txt](configurations/running-config.txt).
4. Le tableau de recette T1 à T10 avec `OK` ou `NOK` et la cause en cas d'échec.
5. Une demi-page de synthèse : difficulté rencontrée, méthode de diagnostic, amélioration proposée.

⚠️ Un test « NOK » non expliqué vaut plus de points négatifs qu'un test non réalisé : documentez toujours l'écart entre le attendu et l'observé.
