# Évaluation — Haute disponibilité HSRP et VRRP

## Consignes

Répondez aux 10 questions (1 point chacune), puis analysez le scénario de dépannage (10 points). Total : **20 points**.

## Questions

**Q1.** Quel problème la passerelle virtuelle résout-elle ?

**Q2.** Quel rôle HSRP porte le routeur qui transmet le trafic ?

**Q3.** Quel est le rôle équivalent dans VRRP ?

**Q4.** Quelle est la priorité par défaut d'un routeur HSRP ?

**Q5.** Quelle commande déclare l'IP virtuelle `192.168.10.254` dans le groupe 10 ?

**Q6.** Que permet la commande `standby 10 preempt` ?

**Q7.** Que se passe-t-il si `GigabitEthernet0/1` tombe avec `standby 10 track GigabitEthernet0/1 30` et une priorité de `110` ?

**Q8.** Quelle commande affiche l'état synthétique du groupe HSRP ?

**Q9.** Quelle commande vérifie une configuration VRRP ?

**Q10.** Quel protocole Cisco propriétaire répartit la charge entre plusieurs routeurs de premier saut ?

## Corrigé des questions

| Question | Réponse attendue |
| --- | --- |
| Q1 | La panne de la passerelle par défaut unique, grâce à une IP virtuelle partagée |
| Q2 | `Active` |
| Q3 | `Master` |
| Q4 | 100 |
| Q5 | `standby 10 ip 192.168.10.254` en mode interface |
| Q6 | Reprendre automatiquement le rôle actif si la priorité redevient la plus élevée |
| Q7 | La priorité passe à 80 ; le routeur veille à 100 devient actif |
| Q8 | `show standby brief` |
| Q9 | `show vrrp` ou `show vrrp brief` |
| Q10 | GLBP |

## Scénario de dépannage — 10 points

Après configuration, le PC `192.168.10.10` (passerelle `192.168.10.254`) ne répond plus au `ping` lorsque R1 est éteint. `show standby brief` sur R2 affiche `Standby` avec la priorité `100`, et R1 avait la priorité `110` avec `preempt`. Aucun `track` n'était défini.

1. Expliquez pourquoi R2 n'a pas pris le rôle `Active` (3 points).
2. Donnez les deux commandes manquantes sur R2 et la commande de contrôle (3 points).
3. Après correction, R2 devient actif mais le PC ne répond toujours pas. Citez deux causes possibles avec leur commande de vérification (2 points).
4. Indiquez comment éviter qu'une panne du lien WAN de R1 ne soit détectée trop tard (2 points).

### Corrigé du scénario

1. R1 a été éteint brutalement : R2 doit attendre l'expiration de son timer `hold` (10 secondes par défaut) avant de déclarer l'absence de `hello`. Si le test a été fait immédiatement, R2 est encore `Standby`. Une autre cause est l'absence de configuration HSRP sur l'interface de R2 ou un numéro de groupe différent.
2. Sur R2, en mode interface :

```cisco
R2(config)# interface GigabitEthernet0/0
R2(config-if)# standby version 2
R2(config-if)# standby 10 ip 192.168.10.254
R2(config-if)# standby 10 priority 100
R2(config-if)# standby 10 preempt
R2(config-if)# end
R2# show standby brief
```

3. Causes possibles : le PC utilise une passerelle erronée (`arp -a` sur le PC et `ipconfig` dans Packet Tracer) ; le VLAN ou le câblage du switch est incorrect (`show interfaces status` sur SW1, `show ip interface brief` sur R2). Vérifier aussi que l'adresse MAC vue par le PC est la MAC virtuelle et non celle d'une interface éteinte.
4. Configurer `standby 10 track GigabitEthernet0/1 30` sur R1 : si le WAN tombe, sa priorité passe sous celle de R2 et la bascule est immédiate, sans attendre la perte des `hello` du LAN.

## Grille de notation /20

| Élément | Points |
| --- | --- |
| Questions Q1 à Q10 | 10 |
| Scénario — explication de l'absence de bascule | 3 |
| Scénario — commandes correctives et contrôle | 3 |
| Scénario — deux causes et vérifications | 2 |
| Scénario — track du lien WAN | 2 |
| **Total** | **20** |
