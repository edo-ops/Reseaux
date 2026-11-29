# Topologie du TP-01

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1[PC1 - 192.168.10.10<br/>passerelle 192.168.10.254] ---|Fa0/1| SW1[SW1 - 2960]
    SW1 ---|Fa0/2| R1[R1 - G0/0 192.168.10.1]
    SW1 ---|Fa0/3| R2[R2 - G0/0 192.168.10.2]
    R1 ---|G0/1 - 10.0.12.1/30| R2
    R1 -.->|HSRP groupe 10| VIP[VIP 192.168.10.254]
    R2 -.->|HSRP groupe 10| VIP
```

## Équipements

| Équipement | Modèle Packet Tracer | Interfaces utilisées | Adresse principale | Rôle HSRP |
| --- | --- | --- | --- | --- |
| R1 | Routeur 2911 | `GigabitEthernet0/0`, `GigabitEthernet0/1` | `192.168.10.1` \| `10.0.12.1` | `Active`, priorité 110, avec `track` |
| R2 | Routeur 2911 | `GigabitEthernet0/0`, `GigabitEthernet0/1` | `192.168.10.2` \| `10.0.12.2` | `Standby`, priorité 100 |
| SW1 | Switch 2960 | `Fa0/1`, `Fa0/2`, `Fa0/3` | Non routé (VLAN 1) | Commutation du LAN, aucun HSRP |
| PC1 | PC générique | `FastEthernet0` | `192.168.10.10` | Passerelle configurée sur la VIP `.254` |

## Paramètres du groupe

| Paramètre | Valeur |
| --- | --- |
| Protocole | HSRP version 2 |
| Numéro de groupe | `10` |
| Adresse IP virtuelle | `192.168.10.254` |
| Priorité R1 | `110` (puis `80` si `track` déclenché) |
| Priorité R2 | `100` |
| `preempt` | Activé sur R1 et R2 |
| Interface suivie | `GigabitEthernet0/1` de R1, pénalité `30` |

## Remarques de câblage

- Relier PC1 au port `Fa0/1` de SW1, R1 à `Fa0/2` et R2 à `Fa0/3`.
- Le lien direct R1–R2 utilise `GigabitEthernet0/1` de part et d'autre, sur le réseau `10.0.12.0/30`.
- Laisser les ports en mode `auto` : aucun `speed` ou `duplex` manuel n'est nécessaire.

⚠️ L'IP virtuelle n'est attribuée à aucune interface physique. Si le PC reçoit des réponses ARP de l'adresse MAC réelle de R1, le groupe HSRP n'est pas actif : vérifier `show standby brief`.
