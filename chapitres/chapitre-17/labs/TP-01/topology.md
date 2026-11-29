# 17 — TP 01 : topologie

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC["PC-LAN<br/>192.168.10.10/24"] --- SW["Switch 2960<br/>VLAN 1"]
    SW ---|"Gi0/0<br/>ACL LAN-POLICY in"| R1["R1 Cisco 2911"]
    R1 ---|"Gi0/1<br/>203.0.113.1/30<br/>ACL ANTI-SPOOF in"| R2["R2 Cisco 2911"]
    R2 ---|"Gi0/1<br/>198.51.100.1/24"| SRV["SRV-EXT<br/>198.51.100.10/24<br/>HTTP + HTTPS"]
```

## Équipements

| Équipement | Modèle Packet Tracer | Interface | Adresse IP | Rôle |
|---|---|---|---|---|
| R1 | Routeur 2911 | GigabitEthernet0/0 | `192.168.10.1/24` | Passerelle LAN, ACL `LAN-POLICY` en `in` |
| R1 | Routeur 2911 | GigabitEthernet0/1 | `203.0.113.1/30` | Lien WAN, ACL `ANTI-SPOOF` en `in` |
| R2 | Routeur 2911 | GigabitEthernet0/0 | `203.0.113.2/30` | Routeur du fournisseur simulé |
| R2 | Routeur 2911 | GigabitEthernet0/1 | `198.51.100.1/24` | Passerelle du serveur externe |
| PC-LAN | PC PT | FastEthernet0 | `192.168.10.10/24` | Client testeur, passerelle `192.168.10.1` |
| SRV-EXT | Server PT | FastEthernet0 | `198.51.100.10/24` | Serveur HTTP et HTTPS, passerelle `198.51.100.1` |
| SW | Switch 2960 | — | — | Connexion LAN, configuration par défaut |

## Points d'observation

| Point | Ce qui est observé |
|---|---|
| `Gi0/0` de R1, sens `in` | Trafic initié par le PC : HTTP, HTTPS, ICMP autorisés |
| `Gi0/1` de R1, sens `in` | Trafic arrivant d'Internet : sources privées refusées |
| `show access-lists` | Compteurs de correspondances par ligne |
| Client Web du PC | Accès ou refus des services du serveur externe |

⚠️ L'ACL `LAN-POLICY` ne concerne pas le trafic initié depuis `SRV-EXT` vers le PC : ce trafic entre par `Gi0/1` et sort par `Gi0/0`. Le détail des adresses figure dans [addressing.md](addressing.md).
