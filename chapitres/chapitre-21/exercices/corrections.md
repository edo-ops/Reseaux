# 21. Exercices — corrigés détaillés

Retour aux [questions](questions.md).

## Correction 1 — RSA et certificat

La clé privée sert à signer et à déchiffrer les secrets envoyés au routeur. Toute personne qui l'obtient peut usurper l'identité du routeur, lire les échanges chiffrés et signer des certificats frauduleux. Elle doit rester dans le stockage protégé de l'équipement.

Diffuser seulement une clé publique ne prouve pas à qui elle appartient : un attaquant peut présenter sa propre clé en prétendant être le routeur. Le certificat X.509 lie le nom du titulaire à sa clé publique et porte la signature d'une CA que le client peut vérifier.

## Correction 2 — Champs d'un certificat

Il faut contrôler le `Common Name` et le champ `Subject Alternative Name` : c'est l'un de ces champs qui doit contenir le nom DNS ou l'adresse IP saisis dans le navigateur. Si le certificat ne couvre que `R1.exemple.local`, une connexion à `https://192.168.10.1` peut déclencher l'avertissement.

La période de validité est définie par `Not Before` et `Not After`. En dehors de cette fenêtre, le client rejette le certificat même si la signature de la CA est correcte. L'horloge des deux parties doit donc être synchronisée.

## Correction 3 — Commandes Cisco

```cisco
R2(config)# crypto key generate rsa modulus 2048 label CLE_R2
R2# show crypto key mypubkey rsa CLE_R2
R2(config)# username admin privilege 15 secret Cisco-HTTPS-2026
R2(config)# ip http authentication local
R2(config)# ip http secure-server
R2# show ip http server secure status
```

La clé doit exister avant l'activation du serveur HTTPS, sinon IOS ne peut pas présenter de certificat lors de la négociation TLS.

## Correction 4 — Cycle de vie

Ordre correct :

1. Génération de la paire de clés.
2. Création de la CSR (*Certificate Signing Request*).
3. Signature par la CA.
4. Installation du certificat sur le routeur.
5. Renouvellement avant l'expiration.
6. Révocation si le certificat est compromis.

⚠️ Le renouvellement peut réutiliser la paire de clés ou générer une nouvelle paire ; la révocation, elle, rend le certificat invalide avant son expiration.

## Correction 5 — Diagnostic HTTPS

| Cause probable | Vérification ou action |
|---|---|
| Serveur HTTPS désactivé sur R1 | `show ip http server secure status`, puis `ip http secure-server` |
| Aucune clé RSA générée | `show crypto key mypubkey rsa`, puis `crypto key generate rsa` |
| Port ou URL erronés dans le navigateur | utiliser `https://192.168.10.1` et le port 443 |
| Horloge du routeur hors validité | `show clock`, puis `clock set` |
| Authentification locale absente | `show running-config` et commande `username` |

⚠️ L'utilisation de `http://` au lieu de `https://` conduit au serveur HTTP classique, désactivé dans la configuration finale du TP : la page ne s'affiche pas non plus.
