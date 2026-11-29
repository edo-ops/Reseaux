[← 18. IPv6 : adressage, SLAAC, DHCPv6](18-ipv6.md) · [Sommaire](../README.md) · [20. Haute disponibilité : EtherChannel, HSRP, VRRP →](20-haute-disponibilite.md)

---

# 19. QoS et contrôle de congestion

## 19.1 Pourquoi la QoS

La **QoS** (Quality of Service) ne crée pas de bande passante : elle arbitre une capacité limitée. Elle sert à prioriser les flux sensibles (voix, signalisation), limiter les excès, et réduire l'impact de la congestion. Sur un réseau maîtrisé, elle améliore la prévisibilité ; sur Internet, les marquages peuvent être ignorés ou réécrits.

| Problème | Symptôme | Mécanisme |
|---|---|---|
| Congestion | Latence, perte | File d'attente, shaping |
| Flux agressif | Monopolise le lien | Policing, bandwidth |
| Voix dégradée | Gigue, coupures | Priorité stricte, DSCP EF |
| Marquage absent | Pas de différenciation | Classification et marquage |

## 19.2 DSCP et classification

**DSCP** utilise 6 bits dans le champ ToS/Traffic Class. Les valeurs courantes : `EF` (46) pour la voix, `AF41` (34) pour la vidéo, `CS0` (0) pour le best effort. La classification sélectionne le trafic ; le marquage écrit la valeur DSCP ; la politique décide du traitement.

```cisco
Router(config)# class-map match-any VOIX
Router(config-cmap)# match protocol rtp audio
Router(config-cmap)# match dscp ef
Router(config-cmap)# exit
Router(config)# class-map match-any SIGNALISATION
Router(config-cmap)# match dscp cs3
```

⚠️ N'utilisez la priorité stricte que pour un volume faible et maîtrisé. Trop de trafic prioritaire peut affamer les autres files.

## 19.3 Policy-map, priorité, bande passante et police

Un `policy-map` associe des classes à des actions. `priority` réserve une file strictement prioritaire (avec limite). `bandwidth` garantit un minimum en congestion. `police` limite le débit en laissant tomber ou remarquant l'excédent. `shape` lisse le débit en mettant l'excédent en file.

```cisco
Router(config)# policy-map PM-WAN
Router(config-pmap)# class VOIX
Router(config-pmap-c)# priority 256
Router(config-pmap-c)# exit
Router(config-pmap)# class SIGNALISATION
Router(config-pmap-c)# bandwidth 64
Router(config-pmap-c)# exit
Router(config-pmap)# class class-default
Router(config-pmap-c)# fair-queue
Router(config-pmap-c)# exit
```

Exemple de policing :

```cisco
Router(config-pmap-c)# police 2000000 8000 exceed-action drop
```

Exemple de shaping :

```cisco
Router(config-pmap-c)# shape average 1000000
```

| Action | Comportement | Usage typique |
|---|---|---|
| `priority` | File prioritaire à faible latence | Voix |
| `bandwidth` | Garantie minimale | Applications critiques |
| `police` | Dépassement supprimé/remarqué | Limite d'entrée |
| `shape` | Dépassement mis en file | Adaptation au débit WAN |

## 19.4 Application et vérification

La politique s'applique sur une interface, en entrée ou en sortie :

```cisco
Router(config)# interface Serial0/0/0
Router(config-if)# service-policy output PM-WAN
Router(config-if)# exit
Router# show policy-map interface Serial0/0/0
Router# show policy-map
Router# show class-map
```

`show policy-map interface` affiche les paquets classés, la bande passante utilisée, les drops et les actions police/shape. C'est la commande principale de diagnostic QoS.

## 19.5 Auto QoS en aperçu

`auto qos` génère des modèles de QoS prédéfinis selon le contexte (VoIP, confiance, etc.). C'est utile pour démarrer, mais il faut comprendre la configuration générée avant de l'utiliser en production.

```cisco
Switch(config-if)# auto qos voip trust
Switch(config-if)# auto qos voip cisco-phone
```

⚠️ Le support `auto qos` varie fortement selon la plateforme et la version IOS. Dans Packet Tracer, les modèles disponibles sont limités.

## 19.6 Lab Packet Tracer

**Topologie** : `PC1 — R1 — R2 — PC2`. Lien R1-R2 simulé comme WAN série ou GigabitEthernet avec débit contraint. Objectif : prioriser un flux marqué EF et limiter le trafic best effort.

⚠️ **Limitation Packet Tracer** : la QoS est partielle sur les routeurs et commutateurs simulés. Les commandes `class-map`, `policy-map`, `service-policy` et `show policy-map interface` peuvent ne pas être toutes disponibles selon le modèle. Utilisez un routeur ISR (ex. 2911/1941) et testez les commandes dans l'aide CLI avant le lab.

**Configuration R1 (exemple)** :

```cisco
hostname R1
class-map match-any VOIX
 match dscp ef
policy-map PM-WAN
 class VOIX
  priority 128
 class class-default
  fair-queue
interface GigabitEthernet0/0/0
 description VERS-R2
 service-policy output PM-WAN
```

**Vérification** :

```cisco
R1# show class-map
R1# show policy-map
R1# show policy-map interface GigabitEthernet0/0/0
R1# show running-config | section class-map|policy-map
```

**Résultats attendus** : la policy est visible en sortie de l'interface, la classe `VOIX` affiche les compteurs de paquets correspondants, et `class-default` traite le reste du trafic. En absence de trafic EF, les compteurs VOIX restent à zéro ; générez du trafic marqué ou adaptez la classification au lab. Si `service-policy` est refusé, vérifiez le modèle d'équipement dans Packet Tracer.

---

[← 18. IPv6 : adressage, SLAAC, DHCPv6](18-ipv6.md) · [Sommaire](../README.md) · [20. Haute disponibilité : EtherChannel, HSRP, VRRP →](20-haute-disponibilite.md)
