# TP-01 — Prise en main du CLI IOS et découverte d'un réseau

## Objectif du TP

Construire dans Cisco Packet Tracer la topologie PC1—SW1—R1—PC2, configurer les adresses IPv4, explorer les modes du CLI Cisco IOS et vérifier la connectivité de bout en bout avec `ping`.

## Matériel Packet Tracer

| Équipement | Modèle Cisco | Quantité | Rôle |
|---|---|---|---|
| Routeur | 1941 (ou 2911) | 1 | R1, liaison entre les deux LAN |
| Switch | 2960 | 1 | SW1, accès des hôtes du LAN 1 |
| PC | PC-PT | 2 | PC1 et PC2, hôtes terminaux |
| Câbles | Copper Straight-Through | 3 | PC1-SW1, SW1-R1, R1-PC2 |

![Topologie du lab — vue d'ensemble](topology.png)

*Schéma Mermaid détaillé : [topology.md](topology.md).*

## Étapes

### Étape 1 — Construction de la topologie

1. Ouvrez Packet Tracer et déposez un routeur 1941, un switch 2960 et deux PC sur l'espace de travail.
2. Reliez PC1 au port `FastEthernet0/1` de SW1 avec un câble **Copper Straight-Through**.
3. Reliez le port `FastEthernet0/2` de SW1 à `GigabitEthernet0/0` de R1.
4. Reliez `GigabitEthernet0/1` de R1 à `FastEthernet0` de PC2.
5. Vérifiez que les trois liaisons passent au vert après quelques secondes en mode Realtime.

### Étape 2 — Configuration des interfaces du routeur

6. Cliquez sur R1, onglet **CLI**, puis saisissez :

```cisco
Router> enable
Router# configure terminal
Router(config)# hostname R1
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 192.168.10.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface gigabitEthernet 0/1
R1(config-if)# ip address 192.168.20.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
R1# copy running-config startup-config
```

### Étape 3 — Configuration du switch et des PC

7. Sur SW1, configurez l'interface de gestion :

```cisco
Switch> enable
Switch# configure terminal
Switch(config)# hostname SW1
Switch(config)# interface vlan 1
Switch(config-if)# ip address 192.168.10.2 255.255.255.0
Switch(config-if)# no shutdown
Switch(config-if)# exit
Switch(config)# ip default-gateway 192.168.10.1
Switch(config)# end
SW1# copy running-config startup-config
```

8. Sur PC1 : **Desktop → IP Configuration**, saisissez `192.168.10.10`, masque `255.255.255.0`, passerelle `192.168.10.1`.
9. Sur PC2 : **Desktop → IP Configuration**, saisissez `192.168.20.10`, masque `255.255.255.0`, passerelle `192.168.20.1`.

### Étape 4 — Découverte des commandes `show`

10. Sur R1, exécutez les commandes suivantes et notez les résultats :

```cisco
R1# show version
R1# show ip interface brief
R1# show running-config
```

11. Repérez le modèle, la version d'IOS et l'uptime dans `show version` ; vérifiez dans `show ip interface brief` que les deux interfaces sont `up/up` avec les bonnes adresses.

### Étape 5 — Test de connectivité

13. Depuis le CLI de R1, testez les deux LAN :

```cisco
R1# ping 192.168.10.10
R1# ping 192.168.20.10
```

14. Depuis PC1 : **Desktop → Command Prompt**, lancez `ping 192.168.20.10` puis `ping 192.168.10.1`.
15. Passez en mode **Simulation**, cliquez sur un `ping` de PC1 vers PC2 et observez l'onglet **OSI Model** à chaque étape du trajet.

## Vérifications et résultats attendus

| Commande | Résultat attendu |
|---|---|
| `show ip interface brief` sur R1 | Deux interfaces `up/up` avec `.1` en adresse |
| `ping 192.168.20.10` depuis R1 | `Success rate is 100 percent (5/5)` |
| `ping 192.168.20.10` depuis PC1 | 5 réponses, perte 0 % |
| `show version` sur R1 | `Cisco IOS Software`, modèle `1941` |

⚠️ Si le `ping` échoue, vérifiez d'abord l'état `up/up` des interfaces, puis le masque et la passerelle des PC. Une interface `administratively down` se corrige avec `no shutdown`.

Comme livrable, listez les adresses relevées, les états d'interface, les résultats des `ping` et expliquez pourquoi le switch ne relie pas directement PC1 à PC2.
