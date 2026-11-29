# Topologie — TP-01 DHCP et DNS

## Schéma Packet Tracer

```mermaid
graph LR
    PC1[PC1 - client DHCP] ---|"Fa0/10"| SW1[SW1 - VLAN 10]
    SW1 ---|"Fa0/1"| R1[R1 - 192.168.10.1 - pool DHCP]
    SW1 ---|"Fa0/20"| DNS[Server-PT DNS - 192.168.10.53]
    R1 ---|"G0/1 - 10.0.12.1"| R2[R2 - relais - 192.168.20.1]
    R2 ---|"G0/1 - VLAN 20"| PC2[PC2 - client distant]
```

Le cœur du TP est le VLAN 10 : R1 y distribue les baux et le serveur PT y répond aux requêtes DNS. R2 et PC2 forment l'extension facultative de relais DHCP.

## Équipements

| Équipement | Modèle Packet Tracer | Quantité | Interfaces utilisées |
|---|---|---|---|
| R1 | 2911 | 1 | `G0/0` VLAN 10, `G0/1` vers R2 |
| SW1 | 2960-24TT | 1 | `Fa0/1`, `Fa0/10`, `Fa0/20` |
| PC1 | PC-PT | 1 | Carte réseau FastEthernet |
| Serveur DNS | Server-PT | 1 | `Fa0/20`, service DNS actif |
| R2 | 2911 | 1 | `G0/0` vers R1, `G0/1` VLAN 20 |
| PC2 | PC-PT | 1 | Carte réseau FastEthernet |

## Services activés sur le serveur PT

| Service | Paramètre | Valeur |
|---|---|---|
| IP | Adresse | `192.168.10.53 /24` |
| IP | Passerelle | `192.168.10.1` |
| DNS | Enregistrement A | `www.reseau.local` → `192.168.10.80` |
| DNS | Enregistrement A | `r1.reseau.local` → `192.168.10.1` |

⚠️ Le service DNS doit être activé explicitement dans l'onglet *Services* du `Server-PT`, sinon `nslookup` échoue malgré une configuration IOS correcte.
