# Schémas et diagrammes — Introduction à IPv6

## 1. Familles d'adresses IPv6

Le schéma ci-dessous classe les adresses IPv6 selon leur portée. Il s'appuie sur les préfixes normalisés présentés dans le cours.

```mermaid
flowchart TD
    IPV6["Adresse IPv6 128 bits"] -->|"Préfixe 2000::/3"| GLOBAL["Unicast global<br/>adresse publique routable"]
    IPV6 -->|"Préfixe fe80::/10"| LOCAL["Link-local<br/>voisinage et passerelle SLAAC"]
    IPV6 -->|"Préfixe ff00::/8"| MULTI["Multicast<br/>groupes FF02::1 et FF02::2"]
    IPV6 -->|"Cas particuliers"| SPECIAL["::1 boucle locale<br/>:: adresse non spécifiée"]
    GLOBAL --> PREFIX["Préfixe LAN /64<br/>64 bits réseau et 64 bits interface"]
```

**Légende :** les blocs bleus logiques représentent les grandes familles d'adresses ; les étiquettes de flèches indiquent le préfixe qui permet de les identifier sur une interface Cisco IOS.

## 2. Séquence SLAAC simplifiée

Le diagramme de séquence montre comment un PC Packet Tracer obtient son adresse IPv6 et sa passerelle auprès d'un routeur Cisco IOS configuré avec `ipv6 unicast-routing`.

```mermaid
sequenceDiagram
    participant PC as PC Packet Tracer en Auto Config
    participant R1 as Routeur R1 Cisco IOS
    PC->>R1: Router Solicitation vers ff02::2
    R1-->>PC: Router Advertisement avec préfixe /64 et link-local
    PC->>PC: Construction de l'identifiant d'interface
    PC->>PC: Détection d'adresse dupliquée
    PC->>R1: Neighbor Solicitation pour la passerelle link-local
    R1-->>PC: Neighbor Advertisement avec adresse MAC
    Note over PC,R1: PC ping ipv6 vers 2001:db8:1:2::1
```

**Légende :** les flèches pleines correspondent aux messages émis par le PC, les flèches en pointillés aux réponses du routeur, et la note finale représente le test de connectivité du TP.

## 3. Chemin des paquets du TP

```mermaid
flowchart LR
    PC1["PC1 SLAAC<br/>2001:db8:1:1::/64"] -->|"Via link-local fe80::1"| R1["R1<br/>2001:db8:1:12::1"]
    R1 -->|"Lien IPv6 /64"| R2["R2<br/>2001:db8:1:12::2"]
    R2 -->|"Via link-local fe80::2"| PC2["PC2 SLAAC<br/>2001:db8:1:2::/64"]
```

**Légende :** ce dernier schéma résume la topologie IPv6 utilisée pour `show ipv6 route` et `ping ipv6` pendant le laboratoire.
