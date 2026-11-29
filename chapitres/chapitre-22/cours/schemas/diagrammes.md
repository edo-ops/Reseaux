# Schémas — QoS avec MQC

## Diagramme 1 : chaîne de traitement MQC

```mermaid
flowchart LR
    A[Paquet reçu sur l'interface] --> B{Class-map<br/>critères de correspondance}
    B -->|dscp ef| C[Classe CM_VOIX]
    B -->|dscp af11| D[Classe CM_AF11]
    B -->|aucun critère| E[Class-default]
    C --> F[Policy-map PM_WAN]
    D --> F
    E --> F
    F --> G[priority 128<br/>file stricte]
    F --> H[bandwidth percent 30<br/>puis police]
    F --> I[fair-queue<br/>partage équitable]
    G --> J[Service-policy output<br/>sur le lien WAN]
    H --> J
    I --> J
    J --> K[Paquet émis]
```

La lecture se fait de gauche à droite : la `class-map` ne fait que choisir, la `policy-map` décide, la `service-policy` attache la décision à une interface.

## Diagramme 2 : sens d'application sur le TP

```mermaid
flowchart TD
    PC1[PC1 - 192.168.10.10] -->|trafic voix| R1[R1 - routeur sortant]
    R1 -->|service-policy input PM_MARK| M[Marquage DSCP EF]
    M -->|service-policy output PM_WAN| W[Lien WAN R1 - R2]
    W --> R2[R2 - routeur récepteur]
    R2 --> PC2[PC2 - 192.168.20.10]
    R1 -.->|show policy-map interface| V[Vérification des compteurs]
```

Le marquage est appliqué côté entrée de R1 et la priorisation côté sortie WAN : c'est la règle générale « marquer près de la source, planifier près du goulet ».

## Diagramme 3 : décision police ou shape

```mermaid
flowchart TD
    A[Debit du flux] --> B{Depasse le plafond?}
    B -->|non| C[Transmettre tel quel]
    B -->|oui, police| D[Jeter ou remarquer<br/>exceed-action]
    B -->|oui, shape| E[Mettre en file<br/>et etaler]
    E --> F[Latence accrue<br/>mais pas de perte immediate]
    D --> G[Perte immediate<br/>pas de memoire tampon]
```

⚠️ Ces schémas décrivent le comportement IOS attendu. Dans Cisco Packet Tracer, la file de priorité et les compteurs de police ne sont simulés que partiellement : le lab vérifie la structure de la configuration et les affichages `show`.
