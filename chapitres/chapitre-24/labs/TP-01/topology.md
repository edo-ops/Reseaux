# Topologie du TP-01

## Schéma Packet Tracer

```mermaid
flowchart LR
    PC1[PC1 - 192.168.10.10<br/>administration] ---|Fa0/3| SW1[SW1 - 2960<br/>VLAN 1]
    SRV[Serveur PT - 192.168.10.50<br/>SYSLOG et NTP] ---|Fa0/2| SW1
    R1[R1 - 192.168.10.1<br/>agent SNMP] ---|Fa0/1| SW1
    R1 -.->|traps SNMP et logs syslog| SRV
    SRV -.->|synchronisation NTP| R1
```

## Équipements

| Équipement | Modèle Packet Tracer | Interface utilisée | Adresse principale | Rôle dans la supervision |
| --- | --- | --- | --- | --- |
| R1 | Routeur 2911 | `GigabitEthernet0/0` | `192.168.10.1` | Agent SNMP, client syslog, client NTP |
| SW1 | Switch 2960 | `Fa0/1`, `Fa0/2`, `Fa0/3` | Non routé (VLAN 1) | Commutation du réseau de supervision |
| Serveur | Server générique | `FastEthernet0` | `192.168.10.50` | Services SYSLOG et NTP, destination des traps |
| PC1 | PC générique | `FastEthernet0` | `192.168.10.10` | Poste d'administration et test `ping` |

## Services à activer dans Packet Tracer

| Équipement | Onglet | Service | Action attendue |
| --- | --- | --- | --- |
| Serveur | Desktop > IP Configuration | IPv4 | `192.168.10.50` / `255.255.255.0` |
| Serveur | Services > SYSLOG | SYSLOG Service | Activer (`On`) |
| Serveur | Services > NTP | NTP Service | Activer (`On`) |
| R1 | CLI | SNMP, logging, NTP | Voir `running-config.txt` |

## Remarques de câblage

- Utiliser des câbles **copper straight-through** pour les trois liaisons vers SW1.
- Laisser les ports du switch en mode `auto` : aucun VLAN n'est à créer pour ce TP.
- Attendre le passage des voyants au vert avant les tests `ping` et `show ntp associations`.

⚠️ La réception des traps SNMP par le serveur générique n'est pas systématiquement simulée selon la version de Packet Tracer. La configuration IOS reste vérifiable avec `show snmp` et `show snmp host`.
