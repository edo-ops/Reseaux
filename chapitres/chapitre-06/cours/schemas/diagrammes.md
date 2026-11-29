# Schémas et diagrammes — Configuration de base d'un switch

## 1. Hiérarchie des modes Cisco IOS

Le diagramme d'états ci-dessous représente les modes traversés lors de la configuration initiale d'un switch Cisco 2960 dans Packet Tracer.

```mermaid
stateDiagram-v2
    [*] --> UserEXEC: Connexion à la console
    UserEXEC --> PrivEXEC: enable
    PrivEXEC --> UserEXEC: disable
    PrivEXEC --> GlobalConfig: configure terminal
    GlobalConfig --> InterfaceConfig: interface vlan 1
    InterfaceConfig --> GlobalConfig: exit
    GlobalConfig --> LineConfig: line vty 0 15
    LineConfig --> GlobalConfig: exit
    GlobalConfig --> PrivEXEC: end
    PrivEXEC --> [*]: exit
```

**Légende :** `UserEXEC` correspond à l'invite `Switch>`, `PrivEXEC` à `Switch#`, `GlobalConfig` à `Switch(config)#` et les modes fils aux invites `(config-if)#` et `(config-line)#`.

## 2. Établissement d'une session SSH v2

Le diagramme de séquence montre les étapes visibles du point de vue de l'administrateur : configuration du switch, connexion depuis le PC Packet Tracer puis vérification sur le switch.

```mermaid
sequenceDiagram
    participant ADM as Administrateur
    participant SW as SW1 Cisco IOS 2960
    participant PC as PC1 Packet Tracer
    ADM->>SW: hostname, domaine et crypto key generate rsa
    ADM->>SW: ip ssh version 2 et transport input ssh
    ADM->>SW: username admin secret et login local
    ADM->>SW: ip address sur interface vlan 1 puis no shutdown
    PC->>SW: ssh -l admin 192.168.1.2
    SW-->>PC: Demande du mot de passe Admin123
    PC-->>SW: Mot de passe saisi
    SW-->>PC: Invite SW1# avec privilège 15
    ADM->>SW: show ssh et show users
```

**Légende :** les flèches vers le switch représentent la configuration IOS saisie à la console ; les échanges entre PC1 et SW1 illustrent l'authentification SSH v2 et sa vérification.

## 3. Chemin de la configuration sauvegardée

```mermaid
flowchart LR
    RAM["Running-config en RAM<br/>modifications immediates"] -->|"copy running-config startup-config"| NVRAM["Startup-config en NVRAM<br/>conservee au redemarrage"]
    NVRAM -->|"Demarrage du switch"| RAM
```

**Légende :** ce dernier schéma résume pourquoi la commande de copie est indispensable avant de quitter Packet Tracer.
