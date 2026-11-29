# Fonctionnement — Tables de routage et routes statiques

## 1. Décision de transfert

Pour chaque paquet, IOS applique trois étapes : trouver le préfixe le plus long, choisir la source la plus fiable (plus petite AD), puis résoudre le prochain saut en ARP. Si aucune entrée ne correspond, le paquet est abandonné, sauf si une route par défaut existe. La recherche du next-hop fait appel à une **route récursive** : le prochain saut doit lui-même être dans un réseau connecté ou connu.

## 2. Routes connectées

Dès qu'une interface est `up/up` avec une adresse IP, IOS crée automatiquement une route `C` vers le réseau et une route `L` vers l'adresse locale. Aucune commande de routage n'est nécessaire sur le lien direct.

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config)# interface GigabitEthernet0/1
R1(config-if)# ip address 10.0.12.1 255.255.255.252
R1(config-if)# no shutdown
R1# show ip route
```

## 3. Routes statiques vers les LAN distants

Chaque routeur connaît ses voisins par leurs réseaux connectés, mais ignore les LAN éloignés. On ajoute une entrée par préfixe distant avec l'adresse du routeur voisin comme next-hop.

```cisco
R1(config)# ip route 192.168.20.0 255.255.255.0 10.0.12.2
R1(config)# ip route 192.168.30.0 255.255.255.0 10.0.12.2
R2(config)# ip route 192.168.10.0 255.255.255.0 10.0.12.1
R2(config)# ip route 192.168.30.0 255.255.255.0 10.0.23.2
```

R2 est le point central : il connaît les deux LAN périphériques et les deux liens point à point.

## 4. Route par défaut du côté succursale

Un routeur de bord n'a pas besoin de connaître tous les préfixes : une route par défaut suffit pour joindre le reste du réseau.

```cisco
R3(config)# ip route 0.0.0.0 0.0.0.0 10.0.23.1
R3# show ip route static
S*   0.0.0.0/0 [1/0] via 10.0.23.1
```

R1 et R2 gardent des routes spécifiques vers les LAN distants ; la route par défaut ne sert que si aucun préfixe plus long ne correspond.

## 5. Interface sortante et route flottante

Sur un lien point à point, l'interface sortante est acceptable. Une route flottante avec une AD élevée sert de secours.

```cisco
R1(config)# ip route 192.168.30.0 255.255.255.0 GigabitEthernet0/1
R1(config)# ip route 192.168.30.0 255.255.255.0 10.0.12.2 200
R1# show ip route 192.168.30.0
```

⚠️ La première entrée (AD 1) est active ; la seconde (AD 200) n'apparaît dans la table que si la première est supprimée.

## 6. Vérification et suivi du chemin

```cisco
R1# show ip route
R1# show ip route static
R1# show ip route 192.168.30.0
R1# ping 192.168.30.10
R1# traceroute 192.168.30.10
R1# show arp
```

`traceroute` affiche un routeur par ligne avec son adresse et le temps aller-retour. Les étoiles `*` signalent une absence de réponse aux ICMP Time Exceeded, ce qui ne signifie pas forcément que le trafic utilisateur est bloqué.

## 7. Dépannage méthodique

Si le ping échoue, vérifier dans cet ordre : état `up/up` des interfaces, adresse et masque de la passerelle du PC, présence du préfixe distant dans `show ip route`, adresse du next-hop joignable avec `ping`, puis route de retour sur le routeur destination. Une sortie `S 192.168.30.0/24 [1/0] via 10.0.12.2` confirme que la route est bien installée ; si le next-hop est hors réseau connecté, la route reste inactive faute de résolution récursive.
