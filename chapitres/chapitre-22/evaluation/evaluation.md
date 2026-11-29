# Évaluation — QoS avec MQC

## Consignes

Répondez aux 10 questions (1 point chacune), puis traitez le scénario de dépannage (10 points). Total : **20 points**.

## Questions

**Q1.** Quelle est la valeur décimale du DSCP `EF` ?

**Q2.** Que signifie le suffixe `1` dans `AF11` ?

**Q3.** Quelle est la différence entre `match-all` et `match-any` dans une `class-map` ?

**Q4.** Quelle commande crée une classe nommée `CM_VOIX` matching `dscp ef` ?

**Q5.** Quelle commande réserve une file de priorité stricte de 128 kbit/s dans une classe ?

**Q6.** Quelle commande attache une politique `PM_WAN` en sortie de `GigabitEthernet0/1` ?

**Q7.** Que fait `police ... exceed-action drop` ?

**Q8.** Pourquoi choisir `shape` plutôt que `police` sur un lien contractuel plus lent que l'interface ?

**Q9.** Quelle commande affiche les compteurs par classe d'une politique appliquée à une interface ?

**Q10.** Quelle limitation QoS est à mentionner lors d'un TP dans Cisco Packet Tracer ?

## Corrigé des questions

| Question | Réponse attendue |
| --- | --- |
| Q1 | 46 |
| Q2 | Niveau de perte faible (premier niveau de la classe AF 1, DSCP 10) |
| Q3 | `match-all` exige tous les critères ; `match-any` suffit d'un seul |
| Q4 | `class-map match-any CM_VOIX` puis `match dscp ef` |
| Q5 | `priority 128` en mode `config-pmap-c` |
| Q6 | `interface GigabitEthernet0/1` puis `service-policy output PM_WAN` |
| Q7 | Les paquets dépassant le plafond sont jetés immédiatement |
| Q8 | `shape` étale les rafales en file au lieu de jeter, évitant les pertes |
| Q9 | `show policy-map interface GigabitEthernet0/1` |
| Q10 | Support QoS partiel : configuration acceptée mais compteurs et files pas toujours simulés |

## Scénario de dépannage — 10 points

Un routeur R1 doit prioriser la voix marquée `EF` vers R2. L'utilisateur rapporte que la voix reste de mauvaise qualité et que `show policy-map interface GigabitEthernet0/1` affiche `0 packets` dans la classe `CM_VOIX_EF`, alors que la classe `class-default` compte de nombreux paquets.

1. Citez **quatre** vérifications à mener, avec la commande IOS correspondante (4 points).
2. Donnez la configuration correcte attendue pour `CM_VOIX_EF`, `PM_WAN_QOS` et l'interface WAN (4 points).
3. Indiquez pourquoi un compteur à zéro n'est pas nécessairement une erreur dans Packet Tracer (2 points).

### Corrigé du scénario

1. Vérifications : `show class-map CM_VOIX_EF` (critère `match dscp ef`), `show policy-map PM_WAN_QOS` (classe et action `priority`), `show running-config interface GigabitEthernet0/1` (présence et direction de `service-policy`), `show policy-map interface GigabitEthernet0/0` (marquage en entrée, `set dscp ef`). Également utile : `show ip interface brief` et `show ip route`.
2. Configuration attendue :

```cisco
class-map match-any CM_VOIX_EF
 match dscp ef
!
policy-map PM_WAN_QOS
 class CM_VOIX_EF
  priority 128
 class class-default
  fair-queue
!
interface GigabitEthernet0/1
 service-policy output PM_WAN_QOS
```

3. Le support QoS est partiel dans Packet Tracer : certains compteurs et la file de priorité ne sont pas réellement simulés. Une configuration validée par `show policy-map` et `show running-config` peut donc afficher des compteurs nuls.

## Grille de notation /20

| Élément | Points |
| --- | --- |
| Questions Q1 à Q10 | 10 |
| Scénario — quatre vérifications pertinentes | 4 |
| Scénario — configuration MQC correcte | 4 |
| Scénario — limite de simulation Packet Tracer | 2 |
| **Total** | **20** |
