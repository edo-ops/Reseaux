# TP-01 — DHCP et DNS sur le VLAN 10

## Objectif

Faire obtenir une adresse automatiquement à PC1 depuis le pool IOS de R1, puis résoudre `www.reseau.local` avec le serveur DNS de Packet Tracer et vérifier le bail avec `show ip dhcp binding` et le cache avec `show hosts`.

## Matériel Packet Tracer

| Équipement | Quantité | Rôle |
|---|---|---|
| Routeur 2911 (Cisco IOS) | 1 | R1, serveur DHCP et client DNS |
| Switch 2960 | 1 | SW1, VLAN 10 |
| PC-PT | 1 | PC1, client DHCP |
| Server-PT | 1 | Serveur DNS `192.168.10.53` |
| Routeur 2911 | 1 | R2, relais DHCP (extension) |
| Câble cuivre droit | 5 | R1—SW1, PC1, serveur, R1—R2, R2—PC2 |

## Étapes

1. Placer R1, SW1, PC1 et le `Server-PT` sur l'espace de travail.
2. Câbler `G0/0` de R1 sur `Fa0/1` de SW1, PC1 sur `Fa0/10` et le serveur sur `Fa0/20`.
3. Configurer l'interface de R1 et le VLAN 10 du switch.

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
SW1(config)# interface FastEthernet0/10
SW1(config-if)# switchport access vlan 10
SW1(config-if)# no shutdown
```

4. Sur le `Server-PT`, onglet *Desktop* puis *IP Configuration* : adresse `192.168.10.53`, masque `255.255.255.0`, passerelle `192.168.10.1`.
5. Dans l'onglet *Services* du serveur, activer DNS et créer les enregistrements `A` : `www.reseau.local` → `192.168.10.80` et `r1.reseau.local` → `192.168.10.1`.
6. Réserver la passerelle, les dix premières adresses et l'adresse du serveur, puis créer le pool.

```cisco
R1(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.10
R1(config)# ip dhcp excluded-address 192.168.10.53
R1(config)# ip dhcp pool VLAN10
R1(dhcp-config)# network 192.168.10.0 255.255.255.0
R1(dhcp-config)# default-router 192.168.10.1
R1(dhcp-config)# dns-server 192.168.10.53
R1(dhcp-config)# domain-name reseau.local
R1(dhcp-config)# lease 7
```

7. Sur PC1, choisir *DHCP* dans la configuration IP, puis attendre l'attribution.
8. Vérifier le bail et le pool sur R1.

```cisco
R1# show ip dhcp binding
R1# show ip dhcp pool
R1# show ip dhcp conflict
```

9. Depuis PC1, exécuter `nslookup www.reseau.local` dans l'invite de commandes : la réponse doit être `192.168.10.80`.
10. Configurer la résolution sur le routeur et consulter le cache.

```cisco
R1(config)# ip domain-name reseau.local
R1(config)# ip name-server 192.168.10.53
R1(config)# end
R1# show hosts
R1# ping r1.reseau.local
R1# clear ip dns cache
```

11. Extension facultative : ajouter R2 sur le VLAN 20, relier `G0/1` de R1 à `G0/0` de R2, créer un second pool sur R1 et taper `ip helper-address 192.168.10.1` sur l'interface `GigabitEthernet0/1` de R2. Un PC2 branché sur R2 doit alors recevoir une adresse du VLAN 20.

## Vérifications attendues

- `show ip dhcp binding` affiche une entrée `Automatic` pour PC1 avec une adresse comprise entre `192.168.10.11` et `192.168.10.254`.
- PC1 affiche la passerelle `192.168.10.1` et le DNS `192.168.10.53`.
- `nslookup www.reseau.local` renvoie `192.168.10.80`.
- `show hosts` contient le nom `r1.reseau.local` associé à `192.168.10.1`.
- Le `ping r1.reseau.local` réussit ; après `clear ip dns cache`, la table est vidée puis se repeuple.
- Si `show ip dhcp conflict` liste une adresse, l'exclure avec `ip dhcp excluded-address` et relancer DHCP sur le client.

## Conclusion

DORA fournit les paramètres IP sans saisie manuelle, tandis que DNS transforme les noms en adresses. Le relais `ip helper-address` étend le service DHCP à des segments distants sans déplacer le serveur.
