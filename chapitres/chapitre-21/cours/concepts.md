# 21. PKI, TLS et HTTPS sur équipements Cisco — concepts clés

## 1. Cryptographie asymétrique et RSA

RSA repose sur une paire de clés : la clé publique peut être diffusée, la clé privée reste secrète. Ce qui est chiffré avec l'une ne peut être déchiffré qu'avec l'autre. La signature numérique inverse le procédé : le signataire utilise sa clé privée, le vérificateur sa clé publique.

| Usage | Clé utilisée | Propriété obtenue |
|---|---|---|
| Chiffrement d'un secret | clé publique du destinataire | confidentialité |
| Signature d'un message | clé privée de l'émetteur | authenticité et intégrité |
| Échange de clés TLS | clé publique du serveur | établissement d'une clé de session |

⚠️ Une clé RSA de 1024 bits est insuffisante : on retient 2048 bits minimum pour un usage pédagogique et 3072 bits ou plus pour un environnement exposé.

## 2. Le certificat X.509

Un certificat lie une identité à une clé publique et est signé par une autorité de certification (CA). Il évite qu'un attaquant substitue sa propre clé publique.

| Champ | Contenu | Rôle |
|---|---|---|
| `Subject` | nom distinctif du titulaire | identité certifiée |
| `Common Name` | par exemple `R1.exemple.local` | nom usuel du serveur |
| `Subject Alternative Name` | noms DNS ou adresses IP supplémentaires | validation moderne du serveur |
| `Issuer` | nom de la CA | origine de la signature |
| `Validity` | dates de début et de fin | période d'utilisation |
| `Public Key` | clé publique du titulaire | matériel de vérification |
| `Signature` | signature de la CA | intégrité du certificat |

⚠️ Un certificat auto-signé n'est pas vérifié par une CA : le navigateur affiche un avertissement tant que l'utilisateur ne l'accepte pas explicitement.

## 3. PKI et cycle de vie

La PKI (*Public Key Infrastructure*) regroupe la CA, les certificats, les listes de révocation et les procédures d'enregistrement. Sur Cisco IOS, un `trustpoint` décrit la CA et les paramètres d'inscription.

| Étape | Action Cisco IOS ou conceptuelle |
|---|---|
| Génération | `crypto key generate rsa` crée la paire de clés locale |
| Demande | CSR signée par la clé privée, envoyée à la CA |
| Authentification | `crypto pki authenticate` installe le certificat de la CA |
| Enregistrement | `crypto pki enroll` obtient le certificat du routeur |
| Vérification | `show crypto pki certificates` et `show crypto pki trustpoints` |
| Renouvellement | nouvelle demande avant l'expiration |
| Révocation | retrait du certificat compromis et consultation de la liste de révocation |

## 4. TLS, HTTPS et FTPS

TLS négocie une session chiffrée entre un client et un serveur. Le serveur présente son certificat, le client vérifie la chaîne de confiance et la date, puis les deux parties dérivent une clé de session pour les échanges suivants.

| Protocole | Port par défaut | Sécurité apportée |
|---|---|---|
| HTTP | 80 | aucun chiffrement |
| HTTPS | 443 | TLS avec authentification du serveur |
| FTP | 21 et 20 | identifiants et données en clair |
| FTPS | 990 en mode implicite ou 21 en mode explicite | TLS appliqué à FTP |

⚠️ TLS 1.0 et 1.1 sont dépréciés ; TLS 1.2 est le minimum recommandé et TLS 1.3 réduit le nombre d'allers-retours de la négociation.

## 5. Spécificités Cisco IOS et Packet Tracer

Sur un routeur Cisco, `ip http secure-server` active le serveur HTTPS intégré et `ip http authentication local` utilise les comptes locaux. La clé RSA sert également au serveur SSH.

| Commande | Observation attendue |
|---|---|
| `show crypto key mypubkey rsa` | empreinte et taille de la clé locale |
| `show ip http server secure status` | état du serveur HTTPS et port d'écoute |
| `show crypto pki trustpoints` | trustpoints déclarés et leur état |
| `show clock` | date et heure nécessaires à la validité des certificats |

⚠️ Si l'horloge du routeur est hors de la période de validité du certificat, la connexion TLS est refusée même si le certificat est valide ailleurs. ⚠️ Dans Packet Tracer, le serveur propose ses services dans l'onglet *Services* : HTTPS et FTPS y sont activés côté serveur, tandis que le client utilise son navigateur intégré.
