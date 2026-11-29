# 14. Schémas et diagrammes : OSPF mono-zone

## 14.1 Topologie du TP en area 0

```mermaid
flowchart LR
    PC1["PC1 - LAN A<br/>192.168.10.10"] --- SW1["SW1"]
    SW1 --- R1["R1<br/>router-id 1.1.1.1"]
    R1 ---|"10.0.12.0/30<br/>R1 DR - R2 BDR"| R2["R2<br/>router-id 2.2.2.2"]
    R2 ---|"10.0.23.0/30<br/>R2 DR - R3 BDR"| R3["R3<br/>router-id 3.3.3.3"]
    R3 --- SW3["SW3"]
    SW3 --- PC3["PC3 - LAN C<br/>192.168.30.10"]
    R2 --- LO["Loopback0<br/>2.2.2.2/32"]
```

Toutes les interfaces et le loopback appartiennent à l'area 0. R2 possède trois réseaux annoncés mais seulement deux interfaces physiques.

## 14.2 Évolution d'une adjacency OSPF

```mermaid
stateDiagram-v2
    [*] --> Down
    Down --> Init: réception d'un hello
    Init --> 2Way: voisinage bidirectionnel
    2Way --> ExStart: élection DR et BDR terminée
    ExStart --> Exchange: négociation maître et séquence
    Exchange --> Loading: échange des DBD
    Loading --> Full: réception des LSA manquantes
    Full --> Down: expiration du dead timer
```

Seuls les états `Full` et `2-Way` sont stables en fonctionnement normal ; les autres sont transitoires.

## 14.3 Construction de la table de routage

```mermaid
flowchart TD
    A["Hello échangés"] --> B["Voisinage 2-Way puis Full"]
    B --> C["Inondation des LSA type 1 et type 2"]
    C --> D["LSDB identique dans l'area 0"]
    D --> E["Algorithme de Dijkstra"]
    E --> F["Arbre de plus court chemin"]
    F --> G["Routes O dans la table de routage"]
```

Le coût total d'un chemin est la somme des coûts des interfaces de sortie. Une modification de topologie déclenche un nouveau calcul SPF et une nouvelle inondation des LSA.
