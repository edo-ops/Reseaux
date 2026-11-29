# TP 01 — ACL étendue HTTP, HTTPS, ICMP et anti-spoofing

## Objectif

Sur R1, autoriser depuis le LAN uniquement HTTP, HTTPS et ICMP vers le réseau externe, refuser tout le reste, puis bloquer sur l'interface WAN toute adresse source usurpant le réseau interne. Vérifier le comportement depuis le PC et depuis le serveur externe dans Packet Tracer.

## Matériel Packet Tracer

- 2 routeurs Cisco 2911 : `R1` (ACL) et `R2` (simulation du fournisseur).
- 1 PC Packet Tracer `PC-LAN` sur `192.168.10.0/24`.
- 1 serveur Packet Tracer `SRV-EXT` sur `198.51.100.0/24`, services **HTTP** et **HTTPS** activés dans l'onglet **Services**.
- 1 switch 2960 pour relier le PC à R1.
- Câbles cuivre droit et câble console.

## Étapes

### 1. Câblage et adresses

1. Relier `PC-LAN` au switch, le switch à `Gi0/0` de R1.
2. Relier `Gi0/1` de R1 à `Gi0/0` de R2, et `Gi0/1` de R2 à `SRV-EXT`.
3. Appliquer le [plan d'adressage](addressing.md).

### 2. Configuration de base

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 203.0.113.1 255.255.255.252
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.2
```

Sur R2, ajouter la route de retour vers le LAN et vérifier les interfaces avec `show ip interface brief`.

### 3. ACL étendue nommée sur le LAN

```cisco
R1(config)# ip access-list extended LAN-POLICY
R1(config-ext-nacl)# 10 permit icmp any any
R1(config-ext-nacl)# 20 permit tcp any any eq 80
R1(config-ext-nacl)# 30 permit tcp any any eq 443
R1(config-ext-nacl)# 40 deny ip any any log
R1(config-ext-nacl)# exit
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group LAN-POLICY in
```

⚠️ L'ordre des lignes est déterminant : la ligne `deny ip any any` doit rester en dernier.

### 4. Anti-spoofing sur le WAN

```cisco
R1(config)# ip access-list extended ANTI-SPOOF
R1(config-ext-nacl)# 10 deny ip 192.168.10.0 0.0.0.255 any
R1(config-ext-nacl)# 20 deny ip 10.0.0.0 0.255.255.255 any
R1(config-ext-nacl)# 30 deny ip 172.16.0.0 0.15.255.255 any
R1(config-ext-nacl)# 40 permit ip any any
R1(config-ext-nacl)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip access-group ANTI-SPOOF in
```

### 5. Tests depuis le PC

1. Depuis `PC-LAN`, ouvrir `http://198.51.100.10` : la page doit s'afficher.
2. Ouvrir `https://198.51.100.10` : la page doit s'afficher.
3. Lancer `ping 198.51.100.10` : les réponses doivent arriver.
4. Tenter Telnet vers `198.51.100.10` : la connexion doit échouer, la ligne 40 est frappée.

### 6. Tests depuis le serveur externe

1. Depuis `SRV-EXT`, lancer un ping vers `192.168.10.10` : les réponses doivent arriver, le trafic entre par `Gi0/1` et n'est pas concerné par `LAN-POLICY`.
2. Depuis la CLI de R1, observer `show access-lists` : les compteurs des lignes 10, 20 et 30 doivent avoir augmenté.

### 7. Vérifications Cisco IOS

```cisco
R1# show access-lists
R1# show ip interface GigabitEthernet0/0
R1# show ip interface GigabitEthernet0/1
R1# show running-config | include access-group
```

⚠️ Si une ACL devait être appliquée aux lignes VTY, garder une session console ouverte pendant la manipulation : une règle mal ordonnée couperait l'accès distant.

## Résultats attendus

- `LAN-POLICY` est appliquée en entrée sur `Gi0/0`, `ANTI-SPOOF` en entrée sur `Gi0/1`.
- HTTP, HTTPS et ICMP depuis le PC fonctionnent ; Telnet est refusé.
- Le ping du serveur externe vers le PC fonctionne.
- `show access-lists` affiche des compteurs non nuls sur les règles autorisées et sur le `deny` explicite.
- Aucune adresse source `192.168.10.0/24` n'est acceptée depuis le lien WAN.
