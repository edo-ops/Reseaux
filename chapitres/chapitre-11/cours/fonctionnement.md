# Fonctionnement — DHCP et DNS avec Cisco IOS et Packet Tracer

## 1. Déroulement DORA

Le client émet un DHCP Discover en broadcast. Le serveur répond par un DHCP Offer contenant une adresse libre, le masque, la passerelle et le DNS. Le client diffuse un DHCP Request pour choisir une offre, puis reçoit le DHCP ACK qui valide le bail. IOS conserve chaque bail dans une table consultable avec `show ip dhcp binding`.

```cisco
R1# show ip dhcp binding
Bindings from all pools not associated with VRF:
IP address          Client-ID        Lease expiration     Type
192.168.10.11       0063.6973.636f.  Nov 30 2026 10:15 AM  Automatic
```

## 2. Créer le pool sur le routeur

Les exclusions sont définies avant le pool afin que les adresses réservées ne soient jamais proposées.

```cisco
R1# configure terminal
R1(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.10
R1(config)# ip dhcp excluded-address 192.168.10.53
R1(config)# ip dhcp pool VLAN10
R1(dhcp-config)# network 192.168.10.0 255.255.255.0
R1(dhcp-config)# default-router 192.168.10.1
R1(dhcp-config)# dns-server 192.168.10.53
R1(dhcp-config)# domain-name reseau.local
R1(dhcp-config)# lease 7
R1(dhcp-config)# exit
```

⚠️ `default-router` doit être l'adresse de l'interface du routeur dans le VLAN client ; sinon les clients ne sortent pas de leur sous-réseau.

## 3. Relayer les broadcasts

Sur une interface qui reçoit des clients DHCP éloignés du serveur, `ip helper-address` convertit le broadcast en unicast vers le serveur.

```cisco
R2(config)# interface GigabitEthernet0/0
R2(config-if)# description VLAN 20 - clients DHCP
R2(config-if)# ip address 192.168.20.1 255.255.255.0
R2(config-if)# ip helper-address 192.168.10.1
R2(config-if)# no shutdown
```

Le serveur doit posséder un pool couvrant `192.168.20.0/24` et les routeurs doivent connaître les deux réseaux. Pour suivre la négociation en cours de test :

```cisco
R1# debug ip dhcp server events
R1# undebug all
```

## 4. Résoudre un nom avec le serveur PT

Dans Packet Tracer, ouvrir le `Server-PT`, onglet *Services* puis *DNS*, activer le service et ajouter des enregistrements `A`. Le routeur interroge ensuite ce serveur.

```cisco
R1(config)# ip domain-name reseau.local
R1(config)# ip name-server 192.168.10.53
R1(config)# end
R1# show hosts
R1# ping r1.reseau.local
R1# clear ip dns cache
```

Sur le `PC-PT`, la commande `nslookup www.reseau.local` affiche l'adresse enregistrée. Le cache du routeur est vidé avec `clear ip dns cache` après modification d'un enregistrement.

## 5. Vérification systématique

```cisco
R1# show ip dhcp pool
R1# show ip dhcp binding
R1# show ip dhcp conflict
R1# show hosts
R1# show running-config | section dhcp
```

Un bail `Automatic` confirme que le pool a répondu. Une adresse listée dans `show ip dhcp conflict` doit être exclue puis libérée. Si `show hosts` reste vide, vérifier `ip name-server` et l'accessibilité du serveur DNS avec `ping`.
