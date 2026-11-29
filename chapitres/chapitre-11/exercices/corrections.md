# Corrigés — Chapitre 11 : DHCP et DNS avec Cisco IOS et Packet Tracer

## Corrigé 1 — Séquence DORA

1. **DHCP Discover** : broadcast du client, il cherche un serveur et demande une adresse.
2. **DHCP Offer** : unicast ou broadcast selon l'implémentation, le serveur propose une adresse, un masque, une passerelle et un DNS.
3. **DHCP Request** : broadcast du client, il choisit l'offre et informe les autres serveurs.
4. **DHCP ACK** : confirmation du serveur avec la durée de bail ; le client configure alors son interface.

Le client n'utilise l'adresse proposée qu'après l'ACK. Le bail est visible avec `show ip dhcp binding`.

## Corrigé 2 — Exclusions

```cisco
R1(config)# ip dhcp excluded-address 172.16.50.1
R1(config)# ip dhcp excluded-address 172.16.50.2 172.16.50.10
R1(config)# ip dhcp excluded-address 172.16.50.53
R1(config)# ip dhcp pool Atelier
R1(dhcp-config)# network 172.16.50.0 255.255.255.0
R1(dhcp-config)# default-router 172.16.50.1
R1(dhcp-config)# dns-server 172.16.50.53
R1(dhcp-config)# domain-name atelier.local
R1(dhcp-config)# lease 3
```

La plage réservée aux imprimantes couvre `.2` à `.9` ; l'exclusion `.2` à `.10` inclut également `.10` pour laisser une marge. Les exclusions doivent être saisies avant ou après le pool, mais elles s'appliquent immédiatement.

## Corrigé 3 — Relais DHCP

Le Discover de PC2 est un broadcast limité : il s'arrête à l'interface de R2 et n'atteint jamais R1. La correction sur R2 :

```cisco
R2(config)# interface GigabitEthernet0/1
R2(config-if)# ip helper-address 192.168.10.1
```

Sur R1, vérifier qu'un pool couvre `192.168.20.0/24` avec `show ip dhcp pool`, que la route de retour vers ce réseau existe, et que `show ip dhcp binding` contient bien le bail de PC2. Le relais ne remplace pas la création du pool.

## Corrigé 4 — DNS sur routeur et sur PC

Trois vérifications : le service DNS est activé sur le `Server-PT`, l'enregistrement `A` est exactement saisi avec le nom complet, et le routeur peut joindre `192.168.10.53` avec `ping`. Configuration du routeur :

```cisco
R1(config)# ip domain-name reseau.local
R1(config)# ip name-server 192.168.10.53
R1(config)# end
R1# show hosts
R1# ping www.reseau.local
```

Sur le PC, la commande est `nslookup www.reseau.local`. Si le nom court est utilisé, le suffixe `domain-name` distribué par DHCP permet de compléter automatiquement le nom.

## Corrigé 5 — Interprétation de bail

`Automatic` signifie que l'adresse a été attribuée dynamiquement par le serveur DHCP et non réservée manuellement. La date indiquée est la fin du bail. Les caractéristiques du pool sont affichées par `show ip dhcp pool`. Pour libérer le bail pendant un test :

```cisco
R1# clear ip dhcp binding 192.168.10.11
```

Le client doit ensuite relancer une demande DHCP (décocher puis recocher DHCP dans Packet Tracer) pour obtenir une nouvelle adresse. Une adresse suspectée en double apparaît dans `show ip dhcp conflict` et doit être exclue.
