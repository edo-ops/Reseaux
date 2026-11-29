[← 19. QoS et contrôle de congestion](19-qos.md) · [Sommaire](../README.md) · [21. Tunnels et réseaux overlay →](21-tunnels-overlay.md)

---

# 20. Haute disponibilité : EtherChannel, HSRP, VRRP

## 20.1 Objectif de la haute disponibilité

La haute disponibilité réseau vise à supprimer les points de défaillance uniques : lien, commutateur, passerelle. **EtherChannel** agrège plusieurs liens physiques ; **HSRP** et **VRRP** fournissent une passerelle virtuelle redondante. Ces mécanismes sont complémentaires.

| Mécanisme | Couche | Protège contre | Limite principale |
|---|---|---|---|
| EtherChannel | L2 | Panne d'un lien membre | Dépend du switch/stacking |
| HSRP | L3 passerelle | Panne du routeur actif | Domaine L2/VLAN |
| VRRP | L3 passerelle | Panne du routeur master | Domaine L2/VLAN |
| GLBP | L3 passerelle | Panne + répartition | Support plateforme |

## 20.2 EtherChannel (LACP/PAgP/statique)

EtherChannel regroupe 2 à 8 liens en un canal logique. Tous les ports membres doivent partager la même configuration : vitesse, duplex, mode trunk/access, VLANs.

```cisco
Switch(config)# interface range GigabitEthernet0/1 - 2
Switch(config-if-range)# channel-group 1 mode active
Switch(config-if-range)# exit
Switch(config)# interface Port-channel1
Switch(config-if)# switchport mode trunk
```

| Mode | Protocole | Signification |
|---|---|---|
| `active` | LACP | Initie la négociation |
| `passive` | LACP | Répond à LACP |
| `desirable` | PAgP | Initie PAgP |
| `auto` | PAgP | Répond à PAgP |
| `on` | Aucun | Forcé, sans négociation |

⚠️ Évitez `mode on` sauf contrainte spécifique : sans protocole, une mauvaise configuration peut créer une boucle ou un canal incohérent.

Vérification :

```cisco
Switch# show etherchannel summary
Switch# show etherchannel port-channel
Switch# show interfaces trunk
```

Dans `show etherchannel summary`, le canal doit être `SU` (Layer 2, in use) et les ports `P` (bundled).

## 20.3 HSRP : passerelle virtuelle Cisco

HSRP élit un routeur **Active** et un **Standby**. Les hôtes utilisent l'IP virtuelle comme passerelle. `preempt` permet à un routeur de priorité supérieure de reprendre le rôle actif.

```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.2 255.255.255.0
R1(config-if)# standby version 2
R1(config-if)# standby 10 ip 192.168.10.1
R1(config-if)# standby 10 priority 110
R1(config-if)# standby 10 preempt

R2(config)# interface GigabitEthernet0/0
R2(config-if)# ip address 192.168.10.3 255.255.255.0
R2(config-if)# standby version 2
R2(config-if)# standby 10 ip 192.168.10.1
R2(config-if)# standby 10 priority 100
R2(config-if)# standby 10 preempt
```

Vérification :

```cisco
R1# show standby
R1# show standby brief
```

Résultat attendu : R1 est `Active`, R2 `Standby`, l'IP virtuelle est `192.168.10.1`.

## 20.4 VRRP et aperçu GLBP

**VRRP** est un standard IETF proche de HSRP. Le routeur élu est **Master**. La syntaxe IOS est similaire :

```cisco
R1(config-if)# vrrp 10 ip 192.168.10.1
R1(config-if)# vrrp 10 priority 110
R1(config-if)# vrrp 10 preempt
R1# show vrrp
```

**GLBP** (Gateway Load Balancing Protocol), aperçu Cisco, va plus loin : il fournit une redondance de passerelle et répartit la charge entre plusieurs forwarders actifs. Il est utile quand on veut utiliser plusieurs routeurs en sortie, mais son support dépend des plateformes.

⚠️ HSRP et VRRP ne doivent pas être considérés comme interchangeables sans test : timers, terminologie et comportement de préemption diffèrent.

## 20.5 Lab Packet Tracer

**Topologie** : `PC1,PC2 — SW1 — R1` et `SW1 — R2`, avec R1/R2 connectés aussi à un réseau amont `203.0.113.0/24`. Les PC utilisent la passerelle virtuelle `192.168.10.1`.

**Configuration HSRP sur R1** :

```cisco
hostname R1
interface GigabitEthernet0/0
 ip address 192.168.10.2 255.255.255.0
 standby 10 ip 192.168.10.1
 standby 10 priority 110
 standby 10 preempt
 no shutdown
```

**Configuration HSRP sur R2** :

```cisco
hostname R2
interface GigabitEthernet0/0
 ip address 192.168.10.3 255.255.255.0
 standby 10 ip 192.168.10.1
 standby 10 priority 100
 standby 10 preempt
 no shutdown
```

**Option EtherChannel entre SW1 et SW2 (si topologie étendue)** :

```cisco
SW1(config)# interface range Fa0/23 - 24
SW1(config-if-range)# channel-group 1 mode active
SW1# show etherchannel summary
```

**Vérification et bascule** :

```cisco
R1# show standby brief
R2# show standby brief
PC1> ping 192.168.10.1
! Désactiver G0/0 sur R1
R1(config)# interface GigabitEthernet0/0
R1(config-if)# shutdown
R2# show standby brief
```

**Résultats attendus** : avant panne, R1 est Active et répond à la VIP. Après `shutdown` sur R1, R2 passe Active et les pings vers `192.168.10.1` reprennent après une courte convergence. `show standby` doit afficher le changement d'état et l'adresse virtuelle active.

---

[← 19. QoS et contrôle de congestion](19-qos.md) · [Sommaire](../README.md) · [21. Tunnels et réseaux overlay →](21-tunnels-overlay.md)
