# Projet 4 — Interconnexion de sites

**Difficulté** : intermédiaire · **Durée** : 5 h · **Environnement** : Cisco Packet Tracer 8.x

## Cahier des charges

Le siège et une agence sont reliés par un réseau public simulé. Le trafic entre sites doit rester privé et chiffré, tandis que l'accès à Internet passe par le NAT du siège. Un tunnel GRE protégé par IPsec transporte les réseaux LAN.

- Siège : LAN `192.168.10.0/24`, WAN `203.0.113.1/30`.
- Agence : LAN `192.168.30.0/24`, WAN `198.51.100.1/30`.
- Tunnel GRE : `10.9.0.1/30` (siège) et `10.9.0.2/30` (agence).
- IPsec : `crypto isakmp policy 10`, AES/SHA, pré-partagé, transform-set ESP-AES/SHA-HMAC.
- PAT sur le siège avec **exemption** du trafic vers l'agence.

## Contraintes

- Le trafic inter-sites ne doit jamais être traduit en IP WAN.
- L'ACL intéressante doit être le miroir exact sur les deux routeurs.
- Aucun service interne (DNS, DHCP) ne doit être accessible depuis le WAN.

## Topologie

```mermaid
flowchart LR
    LAN1[LAN siège] --- R1[R1]
    R1 ---|203.0.113.0/30| ISP[ISP simulé]
    ISP ---|198.51.100.0/30| R2[R2]
    R2 --- LAN2[LAN agence]
    R1 -. GRE/IPsec 10.9.0.0/30 .- R2
```

## Tests d'acceptation

| Test | Depuis | Commande / action | Résultat attendu |
|---|---|---|---|
| Tunnel monté | `R1` | `show interfaces tunnel 0` | `up/up` |
| SA IPsec | `R1` | `show crypto isakmp sa` / `show crypto ipsec sa` | `QM_IDLE`, compteurs qui augmentent |
| Inter-sites | PC siège | `ping 192.168.30.x` | 0 % de perte |
| Pas de NAT inter-sites | `R1` | `show ip nat translations` | Aucune traduction vers `192.168.30.x` |
| Internet | PC siège | `ping 8.8.8.8` | 0 % de perte via PAT |
| Services privés | PC externe | `ping 192.168.20.x` | Échec |

## Grille d'évaluation (/100)

| Critère | Points |
|---|---|
| Plan d'adressage et routage WAN | 15 |
| Tunnel GRE et MTU/MSS | 20 |
| IPsec (isakmp, transform-set, crypto map) | 30 |
| NAT avec exemption et ACL WAN | 20 |
| Tests, captures et documentation | 15 |

## Pistes de correction

Voir les chapitres [16](../../chapitres/chapitre-16/README.md), [17](../../chapitres/chapitre-17/README.md) et [20](../../chapitres/chapitre-20/README.md).

---

[← Projet 3 — Réseau multi-bâtiments](../projet-03-multi-batiments/README.md) · [Projet 5 — Infrastructure sécurisée →](../projet-05-infrastructure-securisee/README.md)
