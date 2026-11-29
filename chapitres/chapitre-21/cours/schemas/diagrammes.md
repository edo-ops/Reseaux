# 21. Schémas et diagrammes — PKI, TLS et HTTPS

## 1. Acteurs d'une infrastructure à clé publique

```mermaid
flowchart LR
    CA[Autorite de certification CA] -->|Certificat signe| R1[Routeur R1 titulaire]
    R1 -->|CSR demande de signature| CA
    PC[Poste client] -->|Connexion HTTPS| R1
    PC -->|Connexion HTTPS ou FTPS| SRV[Serveur Packet Tracer]
    CA -->|Certificat de la CA| PC
    R1 -. Cle privee gardee locale .-> KEY[Stockage protege R1]
```

Le client ne fait pas confiance au routeur parce qu'il le connaît, mais parce qu'il peut vérifier la signature de la CA dans le certificat présenté.

## 2. Cycle de vie du certificat

```mermaid
flowchart TD
    A[Generation de la paire RSA] --> B[Creation du trustpoint]
    B --> C[Generation de la CSR]
    C --> D[Signature par la CA]
    D --> E[Installation du certificat]
    E --> F[Utilisation TLS HTTPS ou FTPS]
    F --> G{Proche de l'expiration ?}
    G -- non --> F
    G -- oui --> C
    F --> H{Compromission ?}
    H -- oui --> I[Revocation et nouvelle demande]
```

⚠️ La révocation n'atteint pas automatiquement tous les clients : ils doivent consulter la liste de révocation ou un service en ligne approprié.

## 3. Établissement d'une session TLS

```mermaid
sequenceDiagram
    participant C as Navigateur du PC
    participant S as Routeur R1 en HTTPS
    C->>S: ClientHello avec versions et suites supportees
    S-->>C: ServerHello et certificat X.509
    C->>C: Verification emetteur, dates et nom du serveur
    C->>S: Echange secret et derive la cle de session
    S-->>C: Confirmation chiffree
    C->>S: Requete HTTP chiffree
    S-->>C: Page web chiffree
```

Si le certificat est auto-signé, la vérification affiche un avertissement : l'utilisateur doit décider explicitement de l'accepter. Dans le TP, cet avertissement est attendu et fait l'objet d'une observation.
