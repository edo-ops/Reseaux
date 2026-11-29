# TP-01 — Observer TCP, UDP et ICMP avec Packet Tracer

## Objectif
Mettre en place un réseau Cisco IOS reliant un PC à un serveur Packet Tracer, puis générer et observer les sessions TCP du service HTTP, les datagrammes UDP du service DNS et les messages ICMP de `ping` et de `traceroute`. L'analyse s'appuie sur `show ip traffic` et sur les sessions visibles avec `show tcp brief`.

## Matériel Packet Tracer
- 2 routeurs Cisco 1941 (R1 et R2), 1 PC-PT (PC1), 1 Server-PT (SRV1).
- 3 câbles copper straight-through.
- Services activés sur SRV1 : HTTP et DNS (enregistrement `srv.exemple.local` vers 192.168.20.80).

## Étapes
### 1. Monter la topologie

1. Déposer les quatre équipements et relier R1 G0/0 à R2 G0/0, PC1 à R1 G0/1, SRV1 à R2 G0/1.
2. Vérifier que tous les ports passent en vert dans Packet Tracer.
### 2. Configurer les routeurs Cisco IOS

3. Sur R1, saisir les adresses et la route vers le LAN du serveur :
```cisco
enable
configure terminal
hostname R1
no ip domain-lookup
interface gigabitEthernet 0/0
 ip address 10.0.0.1 255.255.255.252
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit
ip route 192.168.20.0 255.255.255.0 10.0.0.2
end
```

4. Sur R2, saisir la configuration symétrique :
```cisco
enable
configure terminal
hostname R2
no ip domain-lookup
interface gigabitEthernet 0/0
 ip address 10.0.0.2 255.255.255.252
 no shutdown
 exit
interface gigabitEthernet 0/1
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 exit
ip route 192.168.10.0 255.255.255.0 10.0.0.1
end
```

5. Configurer PC1 (192.168.10.10, masque 255.255.255.0, passerelle 192.168.10.1, DNS 192.168.20.80) et SRV1 (192.168.20.80, masque 255.255.255.0, passerelle 192.168.20.1) dans leur fenêtre Packet Tracer.
### 3. Relever les compteurs initiaux

6. Sur R1, exécuter `clear ip traffic`, puis `show ip traffic` et noter les valeurs TCP, UDP et ICMP.
7. Vérifier les routes avec `show ip route static`.
### 4. Générer du trafic ICMP

8. Depuis R1, lancer un ping étendu vers le serveur avec un bit DF activé :
```cisco
R1# ping ip
Target IP address: 192.168.20.80
Repeat count [5]: 10
Datagram size [100]: 1400
Extended commands [n]: y
Source address or interface: 192.168.10.1
Set DF bit in IP header? [no]: yes
```

9. Depuis PC1, exécuter `ping 192.168.20.80` et `tracert 192.168.20.80` dans l'invite de commandes.
10. Depuis R1, exécuter `traceroute 192.168.20.80` et relever les deux sauts.
### 5. Générer du trafic TCP et UDP

11. Depuis PC1, ouvrir le navigateur et saisir `http://srv.exemple.local` pour afficher la page HTTP de SRV1.
12. Depuis PC1, exécuter `nslookup srv.exemple.local` pour générer une requête DNS UDP.
13. Pendant que la page est ouverte, exécuter `show tcp brief` sur R1.
### 6. Analyser les résultats

14. Exécuter `show ip traffic` sur R1 et R2 et comparer avec le relevé initial.
15. Exécuter `show ip interface brief` sur les deux routeurs pour confirmer l'état des interfaces.
## Vérifications

| Commande Cisco IOS | Élément attendu |
| --- | --- |
| `show ip interface brief` | Interfaces `up/up` sur les routeurs |
| `show ip route static` | Une route statique vers chaque LAN distant |
| `show tcp brief` | Session `ESTAB` vers le port 80 de SRV1 |
| `show ip traffic` | Compteurs TCP, UDP et ICMP en hausse |
| `traceroute 192.168.20.80` | Saut 1 à 10.0.0.2, saut 2 au serveur |
## Résultats attendus

- Le ping étendu aboutit avec 10 réponses sur 10 et le bit DF activé.
- Le `tracert` du PC passe par R1 puis R2 avant d'atteindre SRV1.
- La page HTTP s'affiche et `show tcp brief` affiche une session vers 192.168.20.80 sur le port 80.
- Les compteurs TCP, UDP et ICMP ont tous augmenté après les tests.
⚠️ Si le navigateur échoue alors que le ping réussit, vérifier l'enregistrement DNS et le service HTTP de SRV1 avant de modifier les routeurs.
