# 18 — TP 01 : topologie

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC["PC-ADMIN<br/>192.168.10.10/24<br/>client SSH"] ---|"Gi0/0<br/>192.168.10.1/24<br/>no cdp enable"| R1["R1 Cisco 2911<br/>SSH v2 + login block-for"]
    R1 -. "câble console conservé" .- CON["Session console<br/>toujours ouverte"]
```

## Équipements

| Équipement | Modèle Packet Tracer | Interface | Adresse IP | Rôle |
|---|---|---|---|---|
| R1 | Routeur 2911 | GigabitEthernet0/0 | `192.168.10.1/24` | Serveur SSH v2, compte `admin` |
| PC-ADMIN | PC PT | FastEthernet0 | `192.168.10.10/24` | Client SSH, passerelle `192.168.10.1` |
| SW | Switch 2960 (optionnel) | — | — | Connexion du LAN, configuration par défaut |

## Sécurité appliquée

| Élément | Paramètre | Vérification |
|---|---|---|
| Mode privilégié | `enable secret Cisco123!` | `show running-config` |
| Mots de passe lisibles | `service password-encryption` | `show running-config` |
| Compte distant | `username admin secret Admin123!` | `show running-config` |
| Blocage | `login block-for 120 attempts 3 within 60` | `show login failures` |
| Protocole VTY | `transport input ssh` | Tentative Telnet refusée |
| SSH | `ip ssh version 2`, clé RSA 1024 | `show ip ssh` |
| Découverte | `no cdp enable` sur `Gi0/0` | `show cdp neighbors detail` |

⚠️ Le câble console n'est pas un équipement réseau : il sert uniquement à conserver un accès local de secours pendant la configuration à distance. Le détail des adresses est dans [addressing.md](addressing.md).
