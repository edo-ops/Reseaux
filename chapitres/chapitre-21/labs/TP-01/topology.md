# TP-01 — Topologie du service HTTPS

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC[Poste client 192.168.10.10] -->|Fa0/2| S1[Commutateur S1]
    S1 -->|Fa0/1| R1[Routeur R1 192.168.10.1]
    S1 -->|Fa0/3| SRV[Server-PT 192.168.10.20]
    R1 -. HTTPS 443 avec certificat local .-> PC
    SRV -. HTTPS et FTPS .-> PC
```

Le routeur R1 fournit une interface d'administration HTTPS ; le Server-PT fournit les services applicatifs. Les deux sont rejoints par le même LAN commuté.

## Équipements et rôles

| Rôle | Équipement Packet Tracer | Modèle conseillé | Interface utilisée | Adresse IPv4 |
|---|---|---|---|---|
| Routeur avec HTTPS | R1 | 2911 | GigabitEthernet0/1 | 192.168.10.1/24 |
| Commutateur d'accès | S1 | 2960 | Fa0/1, Fa0/2, Fa0/3 | 192.168.10.2/24 |
| Poste client | PC | PC-PT | FastEthernet0 | 192.168.10.10/24 |
| Serveur de services | Serveur | Server-PT | FastEthernet0 | 192.168.10.20/24 |

## Services attendus

| Équipement | Service | Protocole | Port | Configuration |
|---|---|---|---|---|
| R1 | serveur HTTPS intégré | HTTPS | 443 | CLI Cisco IOS |
| Serveur | service web sécurisé | HTTPS | 443 | onglet *Services* de Packet Tracer |
| Serveur | transfert de fichiers sécurisé | FTPS | 990 ou 21 | onglet *Services* de Packet Tracer |

⚠️ Le commutateur S1 reste en configuration de couche 2 : son adresse de gestion sert uniquement à l'administration et n'intervient pas dans la connexion TLS entre le PC et les serveurs. Le plan d'adressage complet figure dans [addressing.md](addressing.md).
