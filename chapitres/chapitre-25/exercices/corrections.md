# Corrigés détaillés — Administration IOS avancée

## Corrigé 1 — Modes et invites

`show ip interface brief` est une commande d'EXEC privilégié. Si l'invite est `Routeur>`, IOS refuse la commande. La séquence est :

```cisco
Routeur> enable
Password:
Routeur# show ip interface brief
```

Si un mot de passe enable est demandé, il a été défini par `enable secret`. Sans secret configuré, `enable` passe directement en `Routeur#`. Le marqueur `^` dans le message d'erreur indique la position exacte du mot non reconnu, ici `show` non disponible dans le mode utilisateur.

## Corrigé 2 — Aide et filtres

```cisco
R1# show running-config | section router ospf
R1# show running-config | include ip address
```

`| section` affiche le bloc complet avec toutes ses sous-lignes (router-id, network, passive-interface), alors que `| begin` affiche tout ce qui suit le motif jusqu'à la fin de la configuration : le résultat contient des centaines de lignes sans intérêt. `| include ip address` liste une ligne par interface adressée, ce qui facilite le comptage. `| count ip address` donne directement le nombre de lignes correspondantes.

## Corrigé 3 — Interprétation d'un `show processes cpu`

- `92%` : charge processeur sur les 5 dernières secondes, très élevée.
- `85%` : part de cette charge due aux interruptions, et non aux processus logiciels.
- `88%` sur 1 minute et `84%` sur 5 minutes : la charge est soutenue, ce n'est pas un pic ponctuel.

Deux causes probables : un débit d'interfaces très élevé avec beaucoup de trafic traité par interruptions, ou une boucle de routage / tempête de diffusion. Commandes utiles :

```cisco
R1# show interfaces | include rate|input errors|drops
R1# show ip route
R1# show processes cpu sorted
R1# show logging | include %LINK|%LINEPROTO
```

Une charge d'interruption dominante oriente vers le trafic ou le matériel ; une charge processeur dominante oriente vers un processus (OSPF, EIGRP, NAT).

## Corrigé 4 — Voisinage et câblage

Trois explications :

1. Le plan de câblage est obsolète : le switch a été remplacé et renommé `SW2`.
2. Un port mal câblé : le câble de R1 `g0/0` arrive sur un autre switch que celui prévu.
3. `SW1` a été renommé `SW2` récemment, ou la mention `SW2` provient d'un équipement connecté en cascade non documenté.

```cisco
R1# show cdp neighbors detail
```

Cette commande affiche l'adresse IP de gestion annoncée, la plateforme, le numéro de série et le port distant : confronter ces valeurs au plan d'adressage permet de trancher. `show lldp neighbors detail` donne la même information dans un format standard.

⚠️ CDP ne s'authentifie pas : l'identifiant annoncé peut être erroné ou usurpé.

## Corrigé 5 — Sauvegarde et rechargement

Sans `copy running-config startup-config`, le redémarrage recharge `startup-config` depuis la NVRAM : toutes les modifications non sauvegardées sont perdues et R1 retrouve son ancienne configuration.

Procédure sûre :

```cisco
R1# copy running-config startup-config
R1# reload in 10
R1# configure terminal
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# ip address 192.0.2.1 255.255.255.0
R1(config-if)# end
R1# ping 192.0.2.2
```

Si le changement coupe l'accès VTY et que l'ingénieur perd la connexion, le rechargement programmé restaure la configuration sauvegardée après 10 minutes. Si la modification est validée, il faut impérativement annuler le timer puis sauvegarder :

```cisco
R1# reload cancel
R1# copy running-config startup-config
```

⚠️ `reload cancel` échoue si le délai est déjà écoulé ; dans ce cas l'équipement a déjà rechargé.
