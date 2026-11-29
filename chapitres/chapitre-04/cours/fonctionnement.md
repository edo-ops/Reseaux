# Fonctionnement — TCP, UDP et ICMP sur Cisco IOS

## 1. Établir une session TCP et l'observer

Depuis le PC du laboratoire, l'ouverture d'une page HTTP déclenche un handshake vers le port 80 du serveur. Le routeur transmet les segments sans participer au handshake, mais il conserve des sessions et des compteurs visibles en CLI.

```cisco
R1# show tcp brief
TCB       Local Address           Foreign Address        (state)
64642F40  192.168.10.1.23         192.168.20.80.80       ESTAB
```

⚠️ L'état `ESTAB` signifie que le handshake à trois échanges est terminé. Si le serveur n'écoute pas, le client reçoit un ICMP de port inaccessible (type 3, code 3) et aucune session n'apparaît. La fermeture utilise des segments `FIN` et `ACK` : la session disparaît de `show tcp brief` alors que le compteur TCP global continue d'augmenter.

## 2. Lire les compteurs de protocoles

`show ip traffic` est la commande de référence pour comparer l'activité TCP, UDP et ICMP. On relève les valeurs avant le test, puis après, et on calcule la différence.

```cisco
R1# show ip traffic
IP statistics:
  TCP:   1428 total, 12 sent, 1416 received
  UDP:   316 total, 154 sent, 162 received
  ICMP:  42 total, 18 sent, 24 received
```

⚠️ `clear ip traffic` remet tous les compteurs à zéro : à utiliser uniquement au début d'une mesure, jamais pendant un dépannage sans avoir noté les valeurs initiales.

## 3. Le ping étendu

Le `ping` simple envoie cinq Echo Request de 100 octets. Le **ping étendu** permet de choisir la source, la taille et le bit DF, ce qui est indispensable pour tester la MTU d'un lien Cisco IOS.

```cisco
R1# ping ip
Target IP address: 192.168.20.80
Repeat count [5]: 10
Datagram size [100]: 1400
Timeout in seconds [2]: 2
Extended commands [n]: y
Source address or interface: 192.168.10.1
Set DF bit in IP header? [no]: yes
Sweep range of sizes [n]:
Sending 10, 1400-byte ICMP Echos to 192.168.20.80, timeout is 2 seconds:
!!!!!!!!!!
```

⚠️ Un point `.` signale une réponse absente, un `!` une réponse reçue. Si le test avec bit DF échoue au-delà de la MTU du lien, augmenter la taille ne fera jamais passer le trafic : il faut réduire la taille ou ajuster la MTU de l'interface.

## 4. Le traceroute et le TTL

`traceroute` envoie des paquets avec un TTL croissant. Le premier routeur répond quand son TTL tombe à zéro, puis le deuxième, jusqu'à la destination.

```cisco
R1# traceroute 192.168.20.80
  1 10.0.0.2 4 msec 4 msec 4 msec
  2 192.168.20.80 8 msec 8 msec 8 msec
R2# show ip interface gigabitEthernet 0/0
  Internet address is 10.0.0.2/30
  MTU is 1500 bytes
```

## 5. UDP et DNS dans le laboratoire

Le serveur Packet Tracer fournit le service DNS sur le port 53 en UDP ; le trafic HTTP ouvre une session TCP sur le port 80. Après les tests, les compteurs du routeur confirment les trois familles de trafic.

```cisco
R1# show ip traffic
  UDP:   322 total, 158 sent, 164 received
  TCP:   1436 total, 16 sent, 1420 received
  ICMP:  52 total, 22 sent, 30 received
```

⚠️ Une requête DNS peut basculer en TCP si la réponse dépasse la taille autorisée en UDP : les deux protocoles sont légitimes pour ce service.

## 6. Méthode de dépannage

1. Vérifier l'adressage et la table de routage avec `show ip route`, puis tester avec `ping`.
2. Tester les ports applicatifs avec `show tcp brief` et comparer `show ip traffic` avant et après.
3. Observer le chemin et le TTL avec `traceroute`.
