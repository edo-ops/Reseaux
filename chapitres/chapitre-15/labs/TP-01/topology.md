# TP-01 : topologie

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1["PC1<br/>192.168.10.10"] --- SW1["SW1"]
    SW1 ---|"G0/0 - area 0"| R1["R1<br/>router-id 1.1.1.1"]
    R1 ---|"G0/1 - 10.0.12.0/30 - area 0"| R2["R2 - ABR et ASBR<br/>router-id 2.2.2.2"]
    R2 --- LO2["Loopback0<br/>2.2.2.2/32 - area 0"]
    R2 ---|"G0/1 - 10.0.23.0/30 - area 10"| R3["R3<br/>router-id 3.3.3.3"]
    R3 --- LO3["Loopback0<br/>192.168.31.1/24 - area 10"]
    R3 ---|"G0/1 - area 10"| SW3["SW3"]
    SW3 --- PC3["PC3<br/>192.168.30.10"]
```

## Équipements

| Équipement | Modèle Packet Tracer | Rôle | Interfaces utilisées |
| --- | --- | --- | --- |
| R1 | Routeur 2911 | Routeur interne de l'area 0 | G0/0, G0/1 |
| R2 | Routeur 2911 | ABR area 0 / area 10, ASBR pour la statique et le default | G0/0, G0/1, Loopback0 |
| R3 | Routeur 2911 | Routeur interne de l'area 10 | G0/0, G0/1, Loopback0 |
| SW1, SW3 | Switch 2960 | Accès des PC aux LAN | FastEthernet0/1 à 0/3 |
| PC1, PC3 | PC générique | Hôtes de test | FastEthernet0 |

## Zones d'appartenance

| Interface | Zone | Remarque |
| --- | --- | --- |
| R1 G0/0 et G0/1 | 0 | LAN A et lien vers l'ABR |
| R2 G0/0 et Loopback0 | 0 | Backbone |
| R2 G0/1 | 10 | Lien vers R3, fait de R2 un ABR |
| R3 G0/0, G0/1 et Loopback0 | 10 | LAN B, lien vers l'ABR, loopback récapitulé |

⚠️ Une interface ne peut pas être annoncée dans deux zones : c'est la présence d'interfaces dans deux areas distinctes qui qualifie R2 d'ABR.
