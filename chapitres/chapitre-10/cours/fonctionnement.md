# Fonctionnement — EtherChannel et agrégation de liens

## 1. Négociation LACP

Chaque membre envoie des PDUs LACP. Un PDU contient l'identité de l'expéditeur (priorité système et adresse MAC), la priorité du port, son numéro et l'état de la liaison. Le récepteur compare ces informations avec sa propre configuration : si les paramètres sont cohérents, le port passe de `Selected` à `In Bundle` et transporte le trafic. Les PDUs lents sont émis toutes les 30 secondes, les rapides toutes les 1 seconde.

| État IOS | Signification |
|---|---|
| `Selected` | Port éligible retenu par LACP |
| `Standby` | Port en attente au-delà des 8 actifs |
| `In Bundle` | Port membre du canal et actif |
| `Suspended` | Incohérence de configuration ou aucun partenaire |

## 2. Création du canal

La commande `channel-group` crée l'interface logique et attache les ports physiques. Le suffixe `mode active` active LACP en initiation.

```cisco
SW1# configure terminal
SW1(config)# interface range FastEthernet0/1 - 2
SW1(config-if-range)# channel-group 1 mode active
SW1(config-if-range)# no shutdown
SW1(config-if-range)# exit
SW1(config)# interface Port-channel 1
SW1(config-if)# description Canal LACP vers SW2
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk native vlan 99
SW1(config-if)# switchport trunk allowed vlan 10,99
SW1(config-if)# exit
```

```cisco
SW2(config)# interface range FastEthernet0/1 - 2
SW2(config-if-range)# channel-group 1 mode active
SW2(config-if-range)# exit
SW2(config)# interface Port-channel 1
SW2(config-if)# switchport mode trunk
SW2(config-if)# switchport trunk native vlan 99
SW2(config-if)# switchport trunk allowed vlan 10,99
SW2(config-if)# exit
```

## 3. Héritage de configuration

Dès l'ajout au canal, les membres reçoivent les paramètres du `Port-channel`. Toute commande `switchport` tapée sur un membre est ignorée ou remplacée. ⚠️ Modifier le trunk sur l'interface logique, jamais sur `FastEthernet0/1` ou `FastEthernet0/2`.

```cisco
SW1(config)# port-channel load-balance src-dst-ip
SW1(config)# lacp system-priority 100
SW1(config)# interface Port-channel 1
SW1(config-if)# no shutdown
SW1(config-if)# end
```

La priorité système plus basse rend le choix des ports déterministe ; sur une interface de couche 3, c'est le canal qui porte l'adresse IP avec `ip address 10.0.12.1 255.255.255.252`.

## 4. Coupure d'un membre

Quand un membre tombe, LACP cesse d'émettre ses PDUs sur ce port. Le switch retire le port du canal sans modifier l'état STP du lien logique : le trafic bascule immédiatement sur les membres restants. Aucune interruption visible pour les hôtes, contrairement à deux liens parallèles où STP en bloquerait un.

```cisco
SW1(config)# interface FastEthernet0/2
SW1(config-if)# shutdown
SW1(config-if)# end
SW1# show etherchannel summary
SW1# show interfaces port-channel 1
```

Au remplacement du câble, `no shutdown` sur le membre déclenche une nouvelle négociation et le port réintègre le canal.

## 5. Vérification et dépannage

```cisco
SW1# show etherchannel summary
SW1# show etherchannel load-balance
SW1# show interfaces port-channel 1
SW1# show interfaces status err-disabled
```

Dans `show etherchannel summary`, le code `PO` désigne le lien logique et `(SU)` signifie *Layer2, In use*. Un membre affiché `(D)` est *down*, `(s)` est *suspended*. Un état `err-disabled` se corrige après avoir aligné la configuration puis redémarré le port avec `shutdown` suivi de `no shutdown`.
