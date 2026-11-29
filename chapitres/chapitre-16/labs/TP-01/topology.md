# 16 — TP 01 : topologie

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC["PC-LAN<br/>192.168.10.20/24"] --- SW["Switch PT<br/>LAN 192.168.10.0/24"]
    SRV["SRV-WEB<br/>192.168.10.10/24<br/>HTTP actif"] --- SW
    SW ---|"Gi0/0"| R1["R1 Cisco 2911<br/>NAT boundary"]
    R1 ---|"Gi0/1<br/>203.0.113.1/30"| R2["R2 Cisco 2911<br/>routeur WAN"]
    R2 ---|"Gi0/1<br/>198.51.100.1/24"| EXT["SRV-EXT<br/>198.51.100.10/24<br/>HTTP actif"]
```

⚠️ Dans Packet Tracer, utiliser des câbles **cuivre droit** entre équipements de types différents. Le PC et le serveur interne partagent le même VLAN par défaut.

## Équipements

| Équipement | Modèle Packet Tracer | Interface | Adresse IP | Rôle |
|---|---|---|---|---|
| R1 | Routeur 2911 | GigabitEthernet0/0 | `192.168.10.1/24` | Passerelle LAN, `ip nat inside` |
| R1 | Routeur 2911 | GigabitEthernet0/1 | `203.0.113.1/30` | Interface WAN, `ip nat outside` |
| R2 | Routeur 2911 | GigabitEthernet0/0 | `203.0.113.2/30` | Simulateur du fournisseur |
| R2 | Routeur 2911 | GigabitEthernet0/1 | `198.51.100.1/24` | Passerelle du réseau externe |
| PC-LAN | PC PT | FastEthernet0 | `192.168.10.20/24` | Client interne, passerelle `192.168.10.1` |
| SRV-WEB | Server PT | FastEthernet0 | `192.168.10.10/24` | Serveur HTTP publié en 8080 |
| SRV-EXT | Server PT | FastEthernet0 | `198.51.100.10/24` | Serveur HTTP externe, passerelle `198.51.100.1` |
| SW | Switch 2960 | — | — | Connexion LAN, config par défaut |

## Remarques de câblage

- Le lien `R1 ↔ R2` est un réseau `/30` : seules les adresses `.1` et `.2` sont utilisables.
- Le service HTTP de `SRV-WEB` et de `SRV-EXT` doit être activé dans l'onglet **Services**.
- Le détail complet des adresses est dans [addressing.md](addressing.md).
