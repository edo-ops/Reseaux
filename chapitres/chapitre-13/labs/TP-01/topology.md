# TP-01 : topologie

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1["PC1<br/>192.168.10.10"] --- SW1["SW1"]
    SW1 --- R1["R1 2911"]
    R1 ---|"Serial0/0/0 - 10.0.12.0/30 - DCE"| R2["R2 2911"]
    R2 ---|"Serial0/0/1 - 10.0.23.0/30 - DCE"| R3["R3 2911"]
    R2 --- SW2["SW2"]
    SW2 --- PC2["PC2<br/>192.168.20.10"]
    R3 --- SW3["SW3"]
    SW3 --- PC3["PC3<br/>192.168.30.10"]
```

## Équipements

| Équipement | Modèle Packet Tracer | Rôle | Interfaces utilisées |
| --- | --- | --- | --- |
| R1 | Routeur 2911 + HWIC-2T | Routeur du LAN A, extrémité DCE du lien 10.0.12.0/30 | G0/0, S0/0/0 |
| R2 | Routeur 2911 + HWIC-2T | Routeur du LAN B, extrémité DCE du lien 10.0.23.0/30 | G0/0, S0/0/0, S0/0/1 |
| R3 | Routeur 2911 + HWIC-2T | Routeur du LAN C, extrémité DTE du lien 10.0.23.0/30 | G0/0, S0/0/0 |
| SW1, SW2, SW3 | Switch 2960 | Accès des PC aux LAN | FastEthernet0/1 à 0/3 |
| PC1, PC2, PC3 | PC générique | Hôtes de test | FastEthernet0 |

## Remarques

- Le module HWIC-2T doit être inséré hors tension avant de câbler les liaisons série.
- Les câbles série Packet Tracer portent une extrémité DCE : c'est de ce côté que `clock rate 64000` est requis.
- Les liaisons entre routeurs utilisent des masques /30 ; les LAN utilisent des masques /24.
