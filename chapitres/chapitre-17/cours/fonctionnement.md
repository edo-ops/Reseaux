# 17. Fonctionnement — écriture et application des ACL

## 17.1 ACL numérotée standard

Une ACL standard filtre uniquement sur l'adresse source. La commande `access-list 10 permit ...` ajoute une ligne à la fin de la liste 10.

```cisco
R1(config)# access-list 10 permit 192.168.10.10 0.0.0.0
R1(config)# access-list 10 permit 192.168.20.0 0.0.0.255
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip access-group 10 out
```

⚠️ Aucune ligne `permit` pour les autres réseaux : le deny implicite les bloque tous.

## 17.2 ACL étendue nommée

La syntaxe nommée permet d'insérer ou de supprimer une ligne précise grâce aux numéros de séquence.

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

Le mot clé `log` envoie un message syslog à chaque correspondance, utile en Packet Tracer pour comprendre ce qui est refusé.

## 17.3 Sens d'application

`in` filtre les paquets qui entrent dans l'interface ; `out` filtre ceux qui en sortent. Le sens détermine quelles adresses sont source et destination au moment du test.

⚠️ Pour modifier une ACL déjà appliquée, travailler dans son mode de configuration plutôt que de supprimer puis recréer la liste : entre les deux, la liste vide bloque tout.

## 17.4 Anti-spoofing sur l'interface externe

```cisco
R1(config)# ip access-list extended ANTI-SPOOF
R1(config-ext-nacl)# 10 deny ip 192.168.10.0 0.0.0.255 any
R1(config-ext-nacl)# 20 deny ip 10.0.0.0 0.255.255.255 any
R1(config-ext-nacl)# 30 deny ip 172.16.0.0 0.15.255.255 any
R1(config-ext-nacl)# 40 permit ip any any
R1(config-ext-nacl)# exit
```

Le masque `0.15.255.255` couvre `172.16.0.0` à `172.31.255.255`, soit tout l'espace privé classe B RFC 1918.

## 17.5 Vérification et compteurs

```cisco
R1# show access-lists
Extended IP access list LAN-POLICY
    10 permit icmp any any (12 matches)
    20 permit tcp any any eq www (5 matches)
    30 permit tcp any any eq 443 (3 matches)
    40 deny ip any any log (8 matches)
R1# show ip interface GigabitEthernet0/0
R1# show running-config | include access-group
```

Les compteurs entre parenthèses indiquent combien de paquets ont correspondu à chaque ligne : ils permettent de confirmer qu'une règle est bien traversée.

## 17.6 Insertion et suppression

```cisco
R1(config)# ip access-list extended LAN-POLICY
R1(config-ext-nacl)# no 20
R1(config-ext-nacl)# 15 permit tcp any any eq 80
R1(config-ext-nacl)# end
R1# clear access-list counters LAN-POLICY
```

⚠️ Si une ACL filtre l'accès VTY, garder une session console ouverte pendant toute la manipulation ; vérifier `transport input ssh` et l'adresse source autorisée avant de quitter la console.
