# TP 01 — PAT et publication HTTP du serveur Packet Tracer

## Objectif

Configurer R1 pour que le LAN `192.168.10.0/24` accède au réseau simulé d'Internet par PAT sur l'adresse de son interface WAN, puis publier le serveur HTTP interne `192.168.10.10` sur le port externe 8080. Observer, vérifier et purger les traductions.

## Matériel Packet Tracer

- 1 routeur Cisco 2911 nommé `R1` (2 interfaces GigabitEthernet).
- 1 routeur Cisco 2911 nommé `R2` (simule le routeur du fournisseur).
- 1 PC Packet Tracer nommé `PC-LAN` sur le LAN.
- 1 serveur Packet Tracer nommé `SRV-WEB` sur le LAN, service HTTP actif.
- 1 serveur Packet Tracer nommé `SRV-EXT` derrière R2, service HTTP actif.
- 4 câbles cuivre straight-through et, si nécessaire, câbles console pour la configuration initiale.

## Étapes

### 1. Câblage et adressage

1. Relier `PC-LAN` et `SRV-WEB` au switch ou directement à `Gi0/0` de R1 selon la topologie fournie.
2. Relier `Gi0/1` de R1 à `Gi0/0` de R2.
3. Relier `Gi0/1` de R2 à `SRV-EXT`.
4. Appliquer les adresses du [plan d'adressage](addressing.md).

### 2. Configuration des interfaces sur R1

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# ip nat inside
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 203.0.113.1 255.255.255.252
R1(config-if)# ip nat outside
R1(config-if)# no shutdown
```

### 3. Routage

```cisco
R1(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.2
R2(config)# ip route 192.168.10.0 255.255.255.0 203.0.113.1
```

⚠️ La route statique sur R2 est nécessaire en Packet Tracer pour que les réponses reviennent vers R1.

### 4. PAT pour les postes internes

```cisco
R1(config)# access-list 1 permit 192.168.10.0 0.0.0.255
R1(config)# ip nat inside source list 1 interface GigabitEthernet0/1 overload
```

### 5. Publication du serveur HTTP

```cisco
R1(config)# ip nat inside source static tcp 192.168.10.10 80 203.0.113.1 8080 extendable
```

Sur `SRV-WEB`, ouvrir l'onglet **Services → HTTP** et vérifier que le service est démarré.

### 6. Tests fonctionnels

1. Depuis `PC-LAN`, lancer une requête HTTP vers `http://198.51.100.10` : la page du serveur externe doit s'afficher.
2. Depuis `PC-LAN`, lancer un ping vers `198.51.100.10` : les réponses doivent arriver.
3. Depuis `SRV-EXT`, ouvrir un navigateur vers `http://203.0.113.1:8080` : la page de `SRV-WEB` doit s'afficher.

### 7. Vérifications `show`

```cisco
R1# show ip interface brief
R1# show ip nat translations
R1# show ip nat statistics
R1# show access-lists
R1# show ip route
```

### 8. Purge et observation

```cisco
R1# clear ip nat translation *
R1# show ip nat translations
```

Relancer ensuite un ping depuis `PC-LAN` et observer la création d'une nouvelle entrée.

## Résultats attendus

- `show ip nat translations` affiche une entrée `tcp 203.0.113.1:8080` vers `192.168.10.10:80` en permanence.
- Les sessions ICMP et HTTP des postes apparaissent avec `203.0.113.1` comme inside global.
- `show ip nat statistics` indique `Inside interfaces: GigabitEthernet0/0` et `Outside interfaces: GigabitEthernet0/1`.
- Après la purge, seules les traductions statiques restent affichées.
- Le client externe atteint le serveur interne par le port 8080.
