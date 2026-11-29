# Concepts — Tables de routage et routes statiques

## 1. Rôle de la table de routage

Un routeur ne connaît pas chaque hôte : il conserve des **préfixes**. Pour chaque paquet, il cherche le préfixe qui couvre l'adresse destination, puis détermine l'interface de sortie et le prochain saut. La table est affichée avec `show ip route`.

| Code | Origine | Distance administrative | Caractéristique |
|---|---|---|---|
| `C` | Connectée | 0 | Interface active avec une adresse IP |
| `L` | Locale | 0 | Adresse de l'interface elle-même |
| `S` | Statique | 1 | Saisie avec `ip route` |
| `D` | EIGRP | 90 | Protocole dynamique Cisco |
| `O` | OSPF | 110 | Protocole dynamique ouvert |
| `R` | RIP | 120 | Protocole dynamique à vecteur de distance |

`S*` désigne la route par défaut. Les routes connectées et statiques sont apprises sans échange de messages entre routeurs.

## 2. Distance administrative et métrique

La distance administrative (AD) classe la **fiabilité de la source** : la plus petite valeur est préférée. La métrique départage ensuite deux routes issues de la **même source**. Une route statique d'AD 1 est donc toujours préférée à une route OSPF d'AD 110, même si son coût est plus élevé.

| Comparaison | Règle retenue |
|---|---|
| Deux sources différentes | AD la plus faible |
| Même source, deux chemins | Métrique la plus faible |
| Préfixes de longueurs différentes | Préfixe le plus long |

## 3. Le préfixe le plus long

La recherche est indépendante de l'ordre de saisie des commandes. Pour la destination `192.168.30.10` :

| Route candidate | Longueur | Retenue |
|---|---|---|
| `0.0.0.0/0` | /0 | Non |
| `192.168.0.0/16` | /16 | Non |
| `192.168.30.0/24` | /24 | Oui |

⚠️ Une route plus spécifique est toujours choisie, même si elle passe par un lien plus lent ou plus coûteux.

## 4. Next-hop ou interface sortante

| Forme | Exemple | Comportement |
|---|---|---|
| Next-hop | `ip route 192.168.30.0 255.255.255.0 10.0.12.2` | Le routeur résout l'adresse du voisin en ARP |
| Interface sortante | `ip route 192.168.30.0 255.255.255.0 GigabitEthernet0/1` | Le routeur ARP directement la destination finale |

⚠️ Sur un lien Ethernet multiaccès, privilégier le **next-hop**. Avec une interface sortante, le routeur demande l'adresse MAC de la destination finale, ce qui exige le *proxy ARP* sur le routeur voisin et peut échouer. Sur un lien point à point de type serial, l'interface sortante est courante.

## 5. Route par défaut et route flottante

La route `0.0.0.0/0` est utilisée uniquement lorsqu'aucune entrée plus spécifique ne correspond. Elle est indispensable pour un routeur de succursale qui envoie tout le trafic inconnu vers le site central. Une **route statique flottante** reçoit une AD élevée (par exemple 200) : elle reste invisible tant qu'une route dynamique meilleure existe et prend le relais si celle-ci disparaît.

```text
S    192.168.30.0/24 [1/0] via 10.0.12.2
S*   0.0.0.0/0 [1/0] via 10.0.12.2
C    10.0.12.0/30 is directly connected, GigabitEthernet0/1
```

Le crochet `[1/0]` se lit `[distance administrative/métrique]`.

## 6. Vérification

| Commande | Usage |
|---|---|
| `show ip route` | Table complète avec codes et horodatages |
| `show ip route static` | Uniquement les routes statiques |
| `show ip route 192.168.30.0` | Entrée correspondant à un préfixe précis |
| `traceroute 192.168.30.10` | Liste des routeurs traversés |
| `show arp` | Résolution du prochain saut en adresse MAC |

## 7. ⚠️ Erreurs fréquentes

- Passerelle du PC différente de l'adresse de l'interface du routeur local.
- Masque erroné dans `ip route` : le préfixe ne couvre jamais la destination visée.
- Route statique pointant vers une adresse elle-même inconnue : il faut une route récursive vers le next-hop.
- Oublier la route de retour : le ping part mais aucune réponse ne revient.
