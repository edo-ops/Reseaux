[← 15. Attaques réseau et durcissement](15-attaques-reseau.md) · [Sommaire](../README.md) · [17. Supervision et détection réseau →](17-supervision-reseau.md)

---

# 16. TLS, PKI et certificats

## 16.1 Chiffrement et certificat X.509

Le chiffrement **symétrique** (AES) est rapide mais exige une clé partagée ; le chiffrement **asymétrique** (RSA) utilise une paire publique/privée et sert à l'authentification ainsi qu'à l'échange de clé. TLS est hybride : RSA négocie le secret, AES protège ensuite les données.

| Objet | Rôle |
|---|---|
| Clé privée | Reste sur l'équipement, ne se partage jamais |
| CSR | Demande signée contenant la clé publique et le nom |
| Certificat X.509 | Lie une identité à une clé publique, signé par une CA |
| Chaîne | Feuille → intermédiaire → racine de confiance |

Un certificat contient un sujet, des dates, des extensions (`subjectAltName`, `keyUsage`) et la signature de l'autorité. Sans SAN correct, le navigateur refuse l'identité même si la signature est valide.

## 16.2 Clés RSA sur IOS

```bash
R1(config)# ip domain-name tp.lan
R1(config)# crypto key generate rsa modulus 1024
R1# show crypto key mypubkey rsa
R1(config)# crypto key zeroize rsa
```

La clé porte le nom `hostname.domaine` : changez le `hostname` **avant** de la générer, sinon le certificat ne correspond plus au nom. `show crypto key mypubkey rsa` affiche la clé publique (jamais la privée). ⚠️ `crypto key zeroize rsa` détruit la clé : SSH et HTTPS deviennent inutilisables. Gardez la **console** ouverte et régénérez immédiatement. En production, exigez `modulus 2048` au minimum (1024 est réservé au laboratoire Packet Tracer).

## 16.3 HTTPS sur le routeur

```bash
R1(config)# ip http secure-server
R1(config)# ip http authentication local
R1(config)# no ip http server
R1(config)# access-list 1 permit 192.168.10.0 0.0.0.255
R1(config)# ip http access-class 1
R1# show ip http server status
```

`ip http secure-server` active TLS sur TCP/443 ; `ip http authentication local` utilise les comptes locaux (`username ... secret`). L'ACL restreint l'administration web au LAN. `show ip http server status` doit indiquer `HTTP secure server: enabled`. ⚠️ Le certificat auto-signé généré par IOS déclenche un avertissement navigateur : c'est normal en lab, pas en production.

## 16.4 Trustpoint et PKI (aperçu)

Un **trustpoint** décrit l'autorité de certification à laquelle on demande un certificat. La séquence type est :

```bash
R1(config)# crypto pki trustpoint TP_LAB
R1(ca-trustpoint)# enrollment url http://ca.tp.lan/certsrv/mscep/mscep.dll
R1(ca-trustpoint)# subject-name CN=R1.tp.lan
R1(ca-trustpoint)# rsakeypair R1.tp.lan
R1(ca-trustpoint)# revocation-check crl
R1(config)# crypto pki authenticate TP_LAB
R1(config)# crypto pki enroll TP_LAB
```

`authenticate` récupère le certificat de la CA, `enroll` soumet la CSR et installe le certificat signé. Packet Tracer ne simule pas entièrement SCEP ni les CRL : cette section est un aperçu de la syntaxe à connaître.

## 16.5 Serveur Packet Tracer en HTTPS/FTPS

Sur l'équipement **Server** de Packet Tracer, ouvrez l'onglet **Services** : activez **HTTP/HTTPS** (page web par défaut) et **FTPS**, puis créez un utilisateur FTP. Depuis le **Web Browser** du PC, saisissez `https://192.168.20.10` et acceptez l'avertissement de certificat auto-signé. Le client FTP du PC utilise le même compte avec le mode sécurisé : contrairement au FTP classique, les identifiants ne circulent pas en clair.

## 16.6 Cycle de vie des certificats

| Étape | Action IOS ou administrative |
|---|---|
| Génération | RSA locale ou CSR envoyée à la CA |
| Signature | CA vérifie l'identité et signe la CSR |
| Installation | Import du certificat et de la chaîne sur l'équipement |
| Surveillance | Date d'expiration, CRL/OCSP accessibles |
| Renouvellement | Nouvelle CSR avant expiration, puis rechargement du service |
| Révocation | Retrait de la CA et publication CRL/OCSP |

Un certificat expiré provoque une panne visible ; une clé privée divulguée provoque une panne silencieuse. Ne réutilisez jamais la même paire de clés sur plusieurs routeurs.

## 16.7 Lab Packet Tracer

**Topologie** : R1 (2911) `G0/0 = 192.168.10.1/24` vers SW1 (2960) et PC1 `192.168.10.10` ; `G0/1 = 192.168.20.1/24` vers Server1 `192.168.20.10`. Sur SW1, les ports `Fa0/1-3` et `Gi0/1` sont en `vlan 10`.

Configuration complète de R1 :

```bash
configure terminal
hostname R1
ip domain-name tp.lan
crypto key generate rsa modulus 1024
username admin secret Cisco123
ip http secure-server
ip http authentication local
no ip http server
access-list 1 permit 192.168.10.0 0.0.0.255
ip http access-class 1
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/1
 ip address 192.168.20.1 255.255.255.0
 no shutdown
line vty 0 4
 login local
 transport input ssh
write memory
```

Configuration de SW1 et activation des services sur Server1 :

```bash
SW1(config)# vlan 10
SW1(config)# interface range Fa0/1-3
SW1(config-if-range)# switchport access vlan 10
SW1(config)# interface Gi0/1
SW1(config-if)# switchport access vlan 10
Server1 : Services → HTTP/HTTPS = on, FTPS = on, utilisateur FTP créé
```

Vérifications et résultats attendus :

```text
R1# show crypto key mypubkey rsa
  Key name: R1.tp.lan
  Usage: General Purpose Key
  Key size: 1024 bits
R1# show ip http server status
  HTTP secure server: enabled
PC1 (Web Browser) : https://192.168.10.1 → invite admin / Cisco123
PC1 (Web Browser) : https://192.168.20.10 → page du serveur
PC1 (FTP client)  : ftp://192.168.20.10, mode sécurisé → connexion OK
```

⚠️ Testez ensuite `crypto key zeroize rsa` **depuis la console** : `show ip http server status` affiche alors le serveur sécurisé désactivé et SSH refuse toute nouvelle session. Régénérez la clé avec `crypto key generate rsa modulus 1024` pour restaurer l'accès.

## 16.8 Dépannage

| Symptôme | Cause probable | Vérification |
|---|---|---|
| HTTPS indisponible | Clé RSA absente ou `ip http secure-server` omis | `show crypto key mypubkey rsa`, `show ip http server status` |
| Avertissement navigateur | Certificat auto-signé | Attendu en lab ; trustpoint signé en production |
| SSH refusé après zeroize | Clé détruite | Console, régénération immédiate |
| Connexion FTP en clair | Service FTPS non activé sur Server1 | Onglet Services du Server PT |

La PKI n'est pas un fichier à copier : c'est une chaîne de confiance à maintenir, avec des clés protégées et des dates surveillées.

---

[← 15. Attaques réseau et durcissement](15-attaques-reseau.md) · [Sommaire](../README.md) · [17. Supervision et détection réseau →](17-supervision-reseau.md)
