# Fonctionnement — HSRP et VRRP pas à pas
## 1. Formation du groupe HSRP

Les routeurs d'un même VLAN partagent un numéro de groupe et échangent des `hello` (3 s par défaut, `hold` de 10 s). L'élection désigne `Active` et `Standby`.
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# standby version 2
R1(config-if)# standby 10 ip 192.168.10.254
R1(config-if)# standby 10 priority 110
R1(config-if)# standby 10 preempt
R1(config-if)# standby 10 track GigabitEthernet0/1 30
```

`standby version 2` active HSRPv2 ; `standby 10 ip` déclare la passerelle virtuelle. La priorité `110` rend R1 actif, `preempt` autorise la reprise et `track` retire 30 points si `G0/1` tombe.
## 2. Routeur veille
```cisco
R2(config)# interface GigabitEthernet0/0
R2(config-if)# ip address 192.168.10.2 255.255.255.0
R2(config-if)# standby version 2
R2(config-if)# standby 10 ip 192.168.10.254
R2(config-if)# standby 10 priority 100
R2(config-if)# standby 10 preempt
```

⚠️ La priorité de R2 doit rester inférieure à celle de R1 : sans `track` sur R1, R2 ne deviendrait jamais actif.
## 3. Comportement lors d'une panne

1. L'interface suivie tombe ou l'actif s'arrête : les `hello` cessent.
2. Le routeur `Standby` expire son timer `hold` et devient `Active`.
3. Il répond à l'ARP pour la VIP avec la MAC virtuelle du groupe.
4. Les postes gardent la même passerelle : la coupure est brève et transparente.

Avec `track GigabitEthernet0/1 30`, la priorité de R1 passe de `110` à `80` : R2 (`100`) devient actif avant même la coupure du LAN.
## 4. Vérification HSRP
```cisco
R1# show standby brief
R2# show standby brief
R1# show standby
R1# show ip arp
```

`show standby brief` affiche l'interface, le groupe, la version, la priorité, l'état et la VIP. `show standby` ajoute les timers, la MAC virtuelle et l'état du suivi.
## 5. VRRP : équivalent standard
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# vrrp 10 ip 192.168.10.254
R1(config-if)# vrrp 10 priority 110
R1(config-if)# vrrp 10 preempt
R1(config-if)# vrrp 10 track GigabitEthernet0/1 30
R2(config)# interface GigabitEthernet0/0
R2(config-if)# vrrp 10 ip 192.168.10.254
R2(config-if)# vrrp 10 priority 100
```
```cisco
R1# show vrrp
R1# show vrrp brief
```

L'élu est `Master`, l'autre `Backup` ; la priorité par défaut vaut `100`. ⚠️ Ne pas activer HSRP et VRRP simultanément sur le même groupe.
## 6. Timers (aperçu)
```cisco
R1(config-if)# standby 10 timers 1 3
R2(config-if)# standby 10 timers 1 3
```

Des timers courts accélèrent la détection mais augmentent le trafic de contrôle. Les deux membres doivent utiliser les mêmes valeurs.
## 7. Test de bascule
```cisco
R1(config)# interface GigabitEthernet0/0
R1(config-if)# shutdown
R2# show standby brief
R1(config-if)# no shutdown
```

Après `shutdown`, R2 passe `Active` en quelques secondes et le `ping` de la VIP reprend. Grâce à `preempt`, R1 redevient `Active` après `no shutdown`.
