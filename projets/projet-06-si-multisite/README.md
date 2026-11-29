# Projet 6 — SI multisite complet

**Difficulté** : expert · **Durée** : 10 h · **Environnement** : Cisco Packet Tracer 8.x

## Cahier des charges

Vous devez concevoir et livrer le système d'information réseau d'une entreprise répartie sur deux sites : siège et agence. Le siège comporte deux VLAN, des services centralisés, une passerelle redondante et un accès Internet ; l'agence dispose d'un LAN unique relié au siège par un tunnel chiffré.

- Siège : VLAN 10 `Utilisateurs` `192.168.10.0/24`, VLAN 20 `Serveurs` `192.168.20.0/24`.
- Agence : VLAN 30 `192.168.30.0/24`.
- Services : DNS, DHCP, NTP, HTTP sur le serveur `192.168.20.10`.
- Routage : OSPF sur les LAN et le tunnel, route par défaut vers l'ISP.
- Redondance : HSRP sur le VLAN 10 avec track du lien WAN.
- Sécurité : ACL WAN, PAT avec exemption inter-sites, SSH v2, HTTPS.
- Supervision : SNMP, syslog et NTP centralisés.
- Documentation : schémas, plan d'adressage, matrix des flux, recette et rapport d'audit.

## Contraintes

- Aucune correction pas à pas : vous décidez du plan d'adressage détaillé et des protocoles.
- Packet Tracer ne simule pas tous les mécanismes : documentez explicitement les limites rencontrées.
- Le projet est évalué sur la cohérence globale, pas sur la ressemblance avec une solution type.

## Topologie attendue

```mermaid
flowchart TB
    subgraph Siege
        PC1[VLAN 10] --- SW1[SW1 / SW2]
        SRV[Server VLAN 20] --- SW1
        SW1 --- R1[R1 HSRP actif]
        SW1 --- R2[R2 HSRP secours]
    end
    R1 --- ISP[ISP simulé]
    R2 --- ISP
    ISP --- R3[R3 agence]
    R3 --- PC2[VLAN 30 agence]
    R1 -. GRE/IPsec .- R3
```

## Tests d'acceptation

| Test | Résultat attendu |
|---|---|
| Inter-VLAN au siège | PC VLAN 10 ↔ serveur VLAN 20 |
| DHCP et DNS | Adresses attribuées, `srv.siege.lan` résolu |
| Inter-sites | PC siège ↔ PC agence via tunnel, sans NAT |
| Redondance | Bascule HSRP sans perte de ping prolongée |
| Internet | Accès à l'ISP simulé via PAT |
| Sécurité | Services internes inaccessibles depuis le WAN |
| Supervision | Logs, traps et horloge reçus par le serveur |
| Audit | `show running-config` conforme au modèle documenté |

## Grille d'évaluation (/100)

| Critère | Points |
|---|---|
| Architecture et plan d'adressage | 20 |
| Configuration (routage, switching, services) | 25 |
| Sécurité et VPN | 20 |
| Redondance et supervision | 15 |
| Recette, audit et documentation | 20 |

## Livrables

1. Cahier des charges commenté et contraintes.
2. Schémas Mermaid et plan d'adressage complet.
3. Fichier `.pkt` et configurations IOS commentées.
4. Tableau des flux autorisés/refusés et captures des `show`.
5. Rapport de recette, rapport d'audit et support de soutenance.

Ce projet correspond au chapitre final : [chapitre 30](../../chapitres/chapitre-30/README.md).

---

[← Projet 5 — Infrastructure sécurisée](../projet-05-infrastructure-securisee/README.md) · [Sommaire général →](../README.md)
