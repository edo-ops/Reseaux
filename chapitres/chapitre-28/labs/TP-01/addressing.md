# 28 — TP-01 : plan d'adressage complet

## 1. Réseaux et services

| VLAN | Nom | Réseau \| masque | Passerelle | Plage DHCP | Services réservés |
|---|---|---|---|---|---|
| 10 | Utilisateurs | `192.168.10.0/24` \| `255.255.255.0` | `192.168.10.1` | `.100` à `.200` | `.53` DNS, `.80` HTTP, `.1` routeur |
| 20 | Invites | `192.168.20.0/24` \| `255.255.255.0` | `192.168.20.1` | `.100` à `.200` | `.1` routeur |
| — | Lien WAN entreprise-ISP | `10.0.0.0/30` \| `255.255.255.252` | — | aucun | `.1` R1, `.2` R-ISP |
| — | Internet simulé | `203.0.113.1/32` | — | aucun | Loopback1 de R-ISP |

Le serveur DHCP d'IOS exclut `.1` à `.99` dans chaque VLAN, ce qui réserve les serveurs et les adresses de gestion.

## 2. Attribution des équipements

| Équipement | Interface | Adresse \| masque | Rôle fonctionnel |
|---|---|---|---|
| `R1` | `Gi0/0.10` | `192.168.10.1/24` | Passerelle VLAN 10, `ip nat inside` |
| `R1` | `Gi0/0.20` | `192.168.20.1/24` | Passerelle VLAN 20, NAT inside, ACL 101 en sortie |
| `R1` | `Gi0/1` | `10.0.0.1/30` | WAN, `ip nat outside`, OSPF area 0 |
| `R1` | `Loopback0` (facultatif) | `1.1.1.1/32` | Stabilité du `router-id` |
| `R-ISP` | `Gi0/0` | `10.0.0.2/30` | Voisin OSPF de R1 |
| `R-ISP` | `Loopback1` | `203.0.113.1/32` | Cible HTTP et cible NAT |
| `SW1` | `Vlan1` | aucune, `shutdown` | Switch hyperviseur de couche 2 |
| `PC1` | `NIC` | DHCP → `192.168.10.100` | Poste utilisateur, HTTP autorisé |
| `PC2` | `NIC` | DHCP → `192.168.20.100` | Poste invité, HTTP interne interdit |
| `Serveur-DNS` | `NIC` | `192.168.10.53/24`, GW `192.168.10.1` | Service DNS actif |
| `Serveur-HTTP` | `NIC` | `192.168.10.80/24`, GW `192.168.10.1` | Service HTTP actif |

## 3. Paramètres DHCP distribués

| Option DHCP | Valeur VLAN 10 | Valeur VLAN 20 |
|---|---|---|
| Network | `192.168.10.0 255.255.255.0` | `192.168.20.0 255.255.255.0` |
| Default-router | `192.168.10.1` | `192.168.20.1` |
| DNS-server | `192.168.10.53` | `192.168.10.53` |
| Domain-name | `entreprise.local` | `entreprise.local` |
| Lease | 7 jours | 7 jours |
| Exclusion | `.1` à `.99` | `.1` à `.99` |

## 4. Traduction, OSPF et filtrage

| Élément | Définition | Remarque |
|---|---|---|
| ACL NAT 1 | `permit 192.168.10.0 0.0.0.255` et `permit 192.168.20.0 0.0.0.255` | Seuls les deux LAN sont traduits |
| PAT | `ip nat inside source list 1 interface Gi0/1 overload` | Une seule adresse publique `10.0.0.1` |
| OSPF 1 | Area 0 : `10.0.0.0/30`, `192.168.10.0/24`, `192.168.20.0/24` | LAN passifs, WAN actif |
| Route par défaut | `0.0.0.0/0` via `10.0.0.2` | Redistribuée avec `default-information originate` |
| ACL 101 | `deny tcp 192.168.20.0/24 host 192.168.10.80 eq 80`, puis `permit ip any any` | Appliquée sur `Gi0/0.20` en sortie |
| DNS PT | `www.entreprise.local` → `192.168.10.80` | Enregistrement A dans le serveur |
| HTTP PT | Serveur `192.168.10.80`, port 80 | Page d'accueil à personnaliser |

⚠️ Toute modification du plan d'adressage doit être répercutée dans **quatre** endroits : le tableau ci-dessus, les pools DHCP, les interfaces du routeur et les sorts de recette.
