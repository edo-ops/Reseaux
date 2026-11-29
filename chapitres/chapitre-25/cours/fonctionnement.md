# Administration IOS avancée — Fonctionnement
## 1. Navigation entre les modes

`enable` ouvre le mode privilégié ; le secret est défini par `enable secret`, jamais par `enable password`. Le `?` liste les commandes du mode courant, la tabulation complète un mot, `exit` recule d'un niveau et `end` retourne en EXEC privilégié.

```cisco
Routeur> enable
Routeur# configure terminal
Routeur(config)# hostname R1
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 10.10.1.1 255.255.255.0
R1(config-if)# no shutdown
R1(config-if)# end
R1# show running-config ?
  include  Include lines that match
  section  Print a section of configuration
```

## 2. Exploration ciblée

Les filtres évitent de parcourir une configuration de plusieurs centaines de lignes. ⚠️ Dans un tableau Markdown, le pipe s'écrit `\|` ; dans un bloc de code il reste `|`.

```cisco
R1# show version
Cisco IOS Software, 2900 Software (C2900-UNIVERSALK9-M), Version 15.1(4)M4
R1 uptime is 2 days, 3 hours, 14 minutes
R1# show running-config | include hostname
hostname R1
R1# show running-config | section router ospf
router ospf 1
```

## 3. Santé processeur, mémoire et inventaire

```cisco
R1# show processes cpu
CPU utilization for five seconds: 8%/2%; one minute: 6%; five minutes: 5%
R1# show memory statistics
Processor   4A4C0100   228172256    45123904   183048352  180104032
R1# show inventory
NAME: "Chassis",  DESCR: "Cisco ISR 2911"
PID: CISCO2911/K9      ,  SN: FDO1912A0B1
```

Une hausse régulière de la mémoire utilisée avec un plus grand bloc libre qui diminue signale une fuite. Un CPU élevé en continu évoque une boucle de routage ou une tempête de diffusion.

## 4. CDP et LLDP en pratique
```cisco
R1# show cdp neighbors
SW1         Gig 0/0        152      S I         WS-C3560   Gig 0/1
R1# show cdp neighbors detail
  IP address: 10.10.1.2
R1(config)# interface gigabitEthernet 0/1
R1(config-if)# no cdp enable
R1(config-if)# no lldp transmit
SW1(config)# lldp run
```

⚠️ CDP n'authentifie pas ses annonces : les confronter au plan de câblage.

## 5. Sauvegarde, rechargement et diagnostic global

```cisco
R1# copy running-config startup-config
[OK]
R1# show startup-config | include hostname
hostname R1
R1# reload in 10
R1# reload cancel
R1# show tech-support | redirect flash:techsupport.txt
```

`reload in 10` est une sécurité : si une modification distante coupe l'accès, l'équipement revient seul à la configuration sauvegardée. Après validation, annuler le timer. `show tech-support` se lit dans cet ordre : version, cause du rechargement, configuration, interfaces, erreurs de couche 2, CPU, mémoire, voisinage.

| Action | Commande | Précaution |
|---|---|---|
| Sauvegarder | `copy running-config startup-config` | vérifier `[OK]` |
| Redémarrer | `reload` | sauvegarder avant |
| Rechargement différé | `reload in 10` | annuler par `reload cancel` |
| Diagnostic complet | `show tech-support` | sortie longue, rediriger |
