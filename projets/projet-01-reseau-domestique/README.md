# Projet 1 — Réseau domestique

**Difficulté** : débutant · **Durée** : 2 h · **Environnement** : Cisco Packet Tracer 8.x

## Cahier des charges

Un foyer dispose d'une box simulée (routeur `R1`), d'un switch `SW1` (2960) et de deux postes `PC-1` et `PC-2`. Les deux postes doivent obtenir une adresse automatiquement, résoudre un nom interne et accéder à un serveur de test.

- Réseau LAN : `192.168.1.0/24`, passerelle `192.168.1.1`.
- DHCP : pool IOS `HOME`, adresses `.10` à `.50` distribuées, `.1` à `.9` exclues.
- DNS : serveur Packet Tracer `192.168.1.53`, enregistrement A `test.home.lan`.
- Le routeur simule l'accès Internet avec une boucle `8.8.8.8/32`.

## Contraintes

- Un seul VLAN (VLAN 1). Aucun routage dynamique.
- Les postes doivent être en DHCP : aucune adresse statique sur les PC.
- Les configurations doivent être sauvegardées.

## Topologie

```mermaid
flowchart LR
    PC1[PC-1 DHCP] --- SW1[SW1 2960]
    PC2[PC-2 DHCP] --- SW1
    SW1 --- R1[R1 1941<br/>192.168.1.1]
    R1 --- BOX[Internet simulé<br/>8.8.8.8]
```

## Tests d'acceptation

| Test | Depuis | Commande / action | Résultat attendu |
|---|---|---|---|
| Adresse automatique | `PC-1` | `ipconfig /all` | `192.168.1.10-50`, passerelle `.1` |
| Adresse automatique | `PC-2` | `ipconfig /all` | Adresse différente de `PC-1` |
| Passerelle | `PC-1` | `ping 192.168.1.1` | 0 % de perte |
| Résolution | `PC-1` | `nslookup test.home.lan` | `192.168.1.53` |
| Internet simulé | `PC-1` | `ping 8.8.8.8` | 0 % de perte |
| Persistance | `R1` | `reload` puis `show ip interface brief` | Configuration conservée |

## Grille d'évaluation (/100)

| Critère | Points |
|---|---|
| Plan d'adressage et cohérence du DHCP | 25 |
| Configuration IOS (routeur, switch, service DNS) | 35 |
| Tests d'acceptation réalisés et documentés | 20 |
| Schéma et documentation | 10 |
| Diagnostic d'une panne volontaire (bail absent) | 10 |

## Pistes de correction

À ouvrir uniquement après avoir réalisé le projet : [chapitre 11](../../chapitres/chapitre-11/README.md), en particulier la section `labs/TP-01/README.md` sur le pool DHCP et le serveur DNS.

---

[← Tous les projets](../README.md) · [Projet 2 — Réseau PME →](../projet-02-reseau-pme/README.md)
