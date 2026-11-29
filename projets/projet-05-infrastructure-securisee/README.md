# Projet 5 — Infrastructure sécurisée

**Difficulté** : avancé · **Durée** : 6 h · **Environnement** : Cisco Packet Tracer 8.x

## Cahier des charges

Une infrastructure comporte un LAN utilisateurs, un LAN serveurs et une zone WAN. Elle doit être durcie : accès administratif par SSH v2 uniquement, ACL de protection, anti-spoofing, HTTPS sur les équipements, passerelle redondante et supervision centralisée.

- SSH v2 avec `username admin secret`, `login local`, `transport input ssh`.
- ACL `WAN-IN` : autoriser uniquement les flux nécessaires, journaliser les refus.
- Anti-spoofing : refuser les sources RFC 1918 arrivant depuis le WAN.
- `ip http secure-server` avec clé RSA 1024 bits.
- HSRP : VIP `192.168.10.254`, priorité 150 sur R1, preempt et track WAN.
- SNMP (community `secure-ro`), syslog et NTP vers le serveur `192.168.20.10`.

## Contraintes

- Conserver une session console pendant l'application des ACL.
- Le plan QoS n'est pas exigé ici (support partiel dans Packet Tracer).
- Toute règle de sécurité doit être justifiée dans un tableau « flux / décision ».

## Topologie

```mermaid
flowchart TB
    PC[PC VLAN 10] --- SW1[SW1]
    SW1 --- R1[R1 actif HSRP]
    SW1 --- R2[R2 secours HSRP]
    R1 --- WAN[WAN / Internet simulé]
    R2 --- WAN
    SW1 --- SRV[Server 192.168.20.10<br/>SNMP syslog NTP HTTPS]
```

## Tests d'acceptation

| Test | Depuis | Commande / action | Résultat attendu |
|---|---|---|---|
| SSH v2 | PC admin | connexion SSH vers R1 | Réussite, version 2 |
| Telnet refusé | PC admin | telnet R1 | Échec |
| ACL | `R1` | `show access-lists` | Compteurs croissants, `deny log` |
| Anti-spoofing | PC externe | ping avec source privée | Refusé |
| HTTPS | PC | navigateur `https://192.168.10.1` | Page sécurisée |
| Bascule HSRP | PC | `shutdown` sur `g0/0` de R1 | R2 devient actif |
| Supervision | `R1` | `show logging`, `show ntp status` | Logs reçus, horloge synchronisée |

## Grille d'évaluation (/100)

| Critère | Points |
|---|---|
| Durcissement SSH et mots de passe | 20 |
| ACL et anti-spoofing | 25 |
| HTTPS / RSA | 15 |
| HSRP et bascule | 20 |
| SNMP/syslog/NTP et documentation | 20 |

## Pistes de correction

Voir les chapitres [18](../../chapitres/chapitre-18/README.md), [19](../../chapitres/chapitre-19/README.md), [21](../../chapitres/chapitre-21/README.md), [23](../../chapitres/chapitre-23/README.md) et [24](../../chapitres/chapitre-24/README.md).

---

[← Projet 4 — Interconnexion de sites](../projet-04-interconnexion-sites/README.md) · [Projet 6 — SI multisite complet →](../projet-06-si-multisite/README.md)
