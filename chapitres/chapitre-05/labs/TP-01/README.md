# TP-01 — Réseau IPv6 avec SLAAC sur Cisco IOS

## Objectif

Construire un réseau IPv6 reliant deux LAN par deux routeurs Cisco IOS, configurer les interfaces avec des adresses globales et link-local, puis activer la configuration automatique SLAAC sur les PC Packet Tracer. Le TP se termine par la vérification des interfaces, des voisins et de la table de routage IPv6, puis par des tests `ping ipv6`.

## Matériel Packet Tracer
- 2 routeurs Cisco 1941 (R1 et R2) avec interfaces GigabitEthernet.
- 2 PC-PT (PC1 et PC2) capables d'obtenir une adresse IPv6 automatiquement.
- 3 câbles copper straight-through.

## Étapes

### 1. Monter et câbler la topologie

1. Déposer R1, R2, PC1 et PC2 dans Packet Tracer.
2. Relier R1 G0/0 à R2 G0/0, PC1 à R1 G0/1 et PC2 à R2 G0/1.
3. Confirmer que les trois liens sont actifs.

### 2. Configurer R1

4. Saisir la configuration IPv6 suivante sur R1 :

```cisco
enable
configure terminal
hostname R1
ipv6 unicast-routing
interface gigabitEthernet 0/0
 ipv6 address 2001:db8:1:12::1/64
 no shutdown
 exit
interface gigabitEthernet 0/1
 ipv6 address fe80::1 link-local
 ipv6 address 2001:db8:1:1::1/64
 no shutdown
 exit
ipv6 route 2001:db8:1:2::/64 2001:db8:1:12::2
end
```

### 3. Configurer R2

5. Saisir la configuration symétrique sur R2 :

```cisco
enable
configure terminal
hostname R2
ipv6 unicast-routing
interface gigabitEthernet 0/0
 ipv6 address 2001:db8:1:12::2/64
 no shutdown
 exit
interface gigabitEthernet 0/1
 ipv6 address fe80::2 link-local
 ipv6 address 2001:db8:1:2::1/64
 no shutdown
 exit
ipv6 route 2001:db8:1:1::/64 2001:db8:1:12::1
end
```

### 4. Activer SLAAC sur les PC

6. Ouvrir la configuration IP de PC1, sélectionner « Auto Config » pour IPv6 et laisser le mode IPv4 sur DHCP.
7. Répéter l'opération sur PC2.
8. Dans l'invite de commandes de chaque PC, exécuter `ipconfig` et relever l'adresse IPv6 globale obtenue et la passerelle link-local.

### 5. Observer le fonctionnement IPv6

9. Sur R1, exécuter `show ipv6 interface brief` : les deux interfaces doivent être `up/up` et afficher leur adresse link-local et leur adresse globale.
10. Sur R1 et R2, exécuter `show ipv6 route` et repérer les routes `C`, `L` et `S`.
11. Sur R1, exécuter `show ipv6 neighbors` après le premier ping du PC1 vers sa passerelle.
12. Sur R1, tester le lien entre routeurs avec `ping ipv6 2001:db8:1:12::2`.
13. Depuis R1, tester le LAN distant avec `ping ipv6 2001:db8:1:2::1 source gigabitEthernet 0/1`.
14. Depuis PC1, exécuter `ping 2001:db8:1:2::1` puis `ping` sur l'adresse IPv6 globale relevée sur PC2.

15. Exécuter `traceroute ipv6 2001:db8:1:2::1` sur R1 et vérifier l'unique saut intermédiaire à 2001:db8:1:12::2.
16. Comparer les passerelles affichées par `ipconfig` sur les PC avec les adresses link-local configurées sur R1 et R2.

## Vérifications

| Commande | Résultat attendu |
| --- | --- |
| `show ipv6 interface brief` | Interfaces `up/up` avec adresses FE80 et 2001:db8 |
| `show ipv6 route` | Routes connectées vers les trois préfixes et route statique distante |
| `show ipv6 neighbors` | Entrées associant les link-local des PC à leur adresse MAC |
| `ping ipv6` | 5 réponses sur 5 vers R2 et vers le LAN distant |
| `ipconfig` sur PC | Adresse 2001:db8:1:1:: ou 2001:db8:1:2:: et passerelle fe80 |

## Résultats attendus

- Chaque PC possède une adresse IPv6 globale dans son préfixe /64 et une passerelle link-local.
- Les ping entre PC1 et PC2 aboutissent grâce aux routes statiques des routeurs.
- Le `traceroute ipv6` passe par l'adresse 2001:db8:1:12::2 de R2.

⚠️ L'adresse exacte attribuée à un PC dépend de son identifiant d'interface : relevez-la avec `ipconfig` plutôt que de la deviner. Si aucun RA n'est reçu, vérifier `ipv6 unicast-routing` et l'état des interfaces avant de recommencer.
