# TP-01 — Topologie du VPN site à site

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1[PC1 192.168.1.10] -->|Fa0/2| S1[Commutateur S1]
    S1 -->|Fa0/1| GR1[R1 Gi0/1 192.168.1.1]
    GR1 --> TUN[R1 Tunnel0 172.16.12.1]
    TUN -->|GRE chiffre| TUN2[R2 Tunnel0 172.16.12.2]
    TUN2 --> GR2[R2 Gi0/1 192.168.2.1]
    GR2 -->|Fa0/1| S2[Commutateur S2]
    S2 -->|Fa0/2| PC2[PC2 192.168.2.10]
    GR1 -->|Gi0/0 203.0.113.1| ISP[Routeur ISP]
    ISP -->|198.51.100.1| GR2B[R2 Gi0/0 198.51.100.2]
```

Le tunnel logique est dessiné en pointillé conceptuel : pour l'ISP, les paquets circulent uniquement entre `203.0.113.1` et `198.51.100.2`.

## Équipements et rôles

| Rôle | Équipement Packet Tracer | Modèle conseillé | Interfaces utilisées |
|---|---|---|---|
| Routeur site 1 | R1 | 2911 | Gi0/0, Gi0/1, Tunnel0 |
| Routeur intermédiaire | ISP | 2911 | Gi0/0, Gi0/1 |
| Routeur site 2 | R2 | 2911 | Gi0/0, Gi0/1, Tunnel0 |
| Commutateur site 1 | S1 | 2960 | Fa0/1, Fa0/2 |
| Commutateur site 2 | S2 | 2960 | Fa0/1, Fa0/2 |
| Poste site 1 | PC1 | PC-PT | FastEthernet0 |
| Poste site 2 | PC2 | PC-PT | FastEthernet0 |

## Liaisons

| Liaison | Extrémité A | Extrémité B | Réseau |
|---|---|---|---|
| WAN côté site 1 | R1 Gi0/0 | ISP Gi0/0 | 203.0.113.0/30 |
| WAN côté site 2 | ISP Gi0/1 | R2 Gi0/0 | 198.51.100.0/30 |
| LAN site 1 | R1 Gi0/1 | S1 Fa0/1 | 192.168.1.0/24 |
| LAN site 2 | R2 Gi0/1 | S2 Fa0/1 | 192.168.2.0/24 |
| Tunnel logique | R1 Tunnel0 | R2 Tunnel0 | 172.16.12.0/30 |

Cinq câbles *Copper Straight-Through* suffisent : deux vers l'ISP, un vers chaque commutateur et un vers chaque PC. ⚠️ Le routeur ISP ne participe ni au GRE ni à IPsec : il assure seulement la joignabilité des adresses publiques.
