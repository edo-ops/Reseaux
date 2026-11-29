# 21. Évaluation — PKI, TLS et HTTPS sur équipements Cisco

## Consignes

Répondez aux dix questions sans consulter le cours, puis traitez le scénario de dépannage. Les commandes attendues sont des commandes Cisco IOS ou des actions Packet Tracer.

## Questions

**Q1.** Quelle propriété apporte la paire de clés RSA et quelle propriété apporte la signature d'un certificat ?

**Q2.** Citez trois champs d'un certificat X.509 et leur rôle.

**Q3.** Pourquoi le certificat est-il nécessaire si la clé publique est déjà connue du client ?

**Q4.** Écrivez la commande de génération d'une clé RSA de 2048 bits nommée `CLE_R1`.

**Q5.** Quelle commande affiche la clé publique locale et quelle commande affiche l'état du serveur HTTPS ?

**Q6.** Décrivez le rôle d'un `crypto pki trustpoint`.

**Q7.** Pourquoi l'horloge du routeur est-elle critique pour TLS ?

**Q8.** Quels sont les ports par défaut de HTTP, HTTPS et du FTPS implicite ?

**Q9.** Dans Packet Tracer, où active-t-on HTTPS et FTPS sur un Server-PT ?

**Q10.** Pourquoi un navigateur affiche-t-il un avertissement pour le certificat du routeur du TP ?

## Corrigé des questions

- **Q1.** RSA permet le chiffrement avec la clé publique et la signature avec la clé privée ; la signature du certificat prouve qu'une CA a validé le lien entre identité et clé publique.
- **Q2.** `Subject` identifie le titulaire, `Issuer` désigne la CA, `Validity` fixe la durée d'utilisation ; on peut aussi citer `Public Key` et `Signature`.
- **Q3.** Sans certificat, rien n'empêche un attaquant de substituer sa propre clé publique : le certificat apporte l'authentification de l'identité.
- **Q4.** `crypto key generate rsa modulus 2048 label CLE_R1`.
- **Q5.** `show crypto key mypubkey rsa` et `show ip http server secure status`.
- **Q6.** Il décrit la CA, le nom de sujet, la paire de clés et le mode d'enregistrement utilisés pour obtenir un certificat.
- **Q7.** Le client vérifie les dates de validité : une horloge incorrecte entraîne le rejet d'un certificat pourtant valide.
- **Q8.** HTTP 80, HTTPS 443, FTPS implicite 990 ; le FTPS explicite utilise le port 21.
- **Q9.** Dans l'onglet *Services* du Server-PT, sections HTTP et FTP.
- **Q10.** Le routeur utilise un certificat auto-signé, donc non vérifié par une CA reconnue par le navigateur.

## Scénario de dépannage

Un étudiant a saisi `ip http secure-server` sur R1. Depuis le PC, `https://192.168.10.1` échoue alors que le ping réussit. Sur R1, `show ip http server secure status` indique que le serveur sécurisé est désactivé et `show crypto key mypubkey rsa` ne renvoie aucune clé. Le trustpoint `TP_CA` est présent.

1. Expliquez la cause de l'échec.
2. Donnez la séquence complète de correction en CLI Cisco IOS.
3. Indiquez deux vérifications puis le test depuis le PC.

### Corrigé du scénario

1. IOS ne peut pas activer le serveur HTTPS sans paire de clés RSA : la commande n'a pas pris effet et le serveur reste désactivé. La présence du trustpoint ne suffit pas, car celui-ci référence une clé qui n'existe pas encore.

2. Correction :

```cisco
R1# clock set 10:00:00 29 November 2026
R1# configure terminal
R1(config)# crypto key generate rsa modulus 2048 label CLE_R1
R1(config)# ip http authentication local
R1(config)# username admin privilege 15 secret Cisco-HTTPS-2026
R1(config)# ip http secure-server
R1(config)# end
R1# copy running-config startup-config
```

3. Vérifications : `show crypto key mypubkey rsa CLE_R1` doit afficher une clé de 2048 bits ; `show ip http server secure status` doit indiquer un serveur actif sur le port 443. Depuis le PC, ouvrir `https://192.168.10.1`, accepter l'avertissement de certificat auto-signé et s'authentifier avec `admin`.

## Grille de notation sur 20 points

| Élément évalué | Points |
|---|---|
| Dix questions (Q1 \| Q10), 1 point chacune | 10 |
| Scénario : diagnostic de l'absence de clé RSA | 2 |
| Scénario : séquence de correction complète | 2 |
| Scénario : vérifications et test client pertinents | 2 |
| Rigueur des commandes IOS et du vocabulaire PKI et TLS | 4 |
| **Total** | **20** |

Une réponse partielle est créditée de 0,5 point si la notion essentielle est exacte. Les réponses qui proposent d'activer le serveur HTTP non sécurisé à la place de HTTPS ne sont pas retenues.
