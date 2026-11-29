# Schémas — Supervision SNMP, syslog et NTP

## Diagramme 1 : flux de supervision

```mermaid
flowchart LR
    R1[R1 - routeur IOS<br/>agent SNMP et client NTP] -->|traps SNMP UDP 162| SRV[Serveur Packet Tracer<br/>SNMP - SYSLOG - NTP]
    R1 -->|messages syslog UDP 514| SRV
    SRV -->|réponses NTP UDP 123| R1
    MG[Poste de supervision] -->|requêtes SNMP GET UDP 161| R1
    R1 -->|réponses SNMP| MG
    SRV -->|consultation des journaux| MG
```

Le routeur est à la fois **agent** SNMP, **émetteur** syslog et **client** NTP. Le serveur centralise les traps et les logs, et sert de référence de temps.

## Diagramme 2 : ordre de mise en service

```mermaid
flowchart TD
    A[Adressage IP et connectivité] --> B[Activation des services<br/>SYSLOG et NTP sur le serveur PT]
    B --> C[service timestamps log datetime]
    C --> D[snmp-server community RO<br/>snmp-server host et enable traps]
    D --> E[logging host et logging trap informational]
    E --> F[ntp server puis attente de convergence]
    F --> G[Vérification<br/>show logging - show ntp status - show snmp]
```

⚠️ La synchronisation NTP doit précéder l'analyse des journaux : sans horloge commune, deux messages émis sur des équipements différents ne peuvent pas être ordonnés.

## Diagramme 3 : chemin d'un événement syslog

```mermaid
sequenceDiagram
    participant IF as Interface GigabitEthernet0/1
    participant R1 as Routeur R1
    participant SRV as Serveur SYSLOG
    IF->>R1: Changement d'état up/down
    R1->>R1: Horodatage avec l'horloge NTP
    R1->>SRV: Message syslog UDP 514 niveau 5
    SRV->>SRV: Affichage dans l'onglet Services SYSLOG
    Note over R1: show logging conserve aussi le message en local
```

Le tampon local (`logging buffered`) et le serveur distant sont deux copies du même événement : le premier survit à une panne du réseau, le second survit à un redémarrage du routeur.
