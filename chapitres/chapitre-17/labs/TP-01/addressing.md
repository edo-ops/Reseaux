# 17 — TP 01 : plan d'adressage

## Réseaux

| Réseau | Masque | Rôle |
|---|---|---|
| `192.168.10.0/24` | `255.255.255.0` | LAN interne, protégé par `LAN-POLICY` |
| `203.0.113.0/30` | `255.255.255.252` | Lien R1 ↔ R2, protégé par `ANTI-SPOOF` |
| `198.51.100.0/24` | `255.255.255.0` | Réseau du serveur externe |

## Équipements

| Équipement | Interface | Adresse IP | Masque | Passerelle par défaut |
|---|---|---|---|---|
| R1 | GigabitEthernet0/0 | `192.168.10.1` | `255.255.255.0` | — |
| R1 | GigabitEthernet0/1 | `203.0.113.1` | `255.255.255.252` | — |
| R2 | GigabitEthernet0/0 | `203.0.113.2` | `255.255.255.252` | — |
| R2 | GigabitEthernet0/1 | `198.51.100.1` | `255.255.255.0` | — |
| PC-LAN | FastEthernet0 | `192.168.10.10` | `255.255.255.0` | `192.168.10.1` |
| SRV-EXT | FastEthernet0 | `198.51.100.10` | `255.255.255.0` | `198.51.100.1` |

⚠️ Le masque du lien WAN doit être identique des deux côtés : `255.255.255.252` (`/30`) sur `R1 Gi0/1` et sur `R2 Gi0/0`. Un masque différent empêche la formation du voisinage.

## Règles d'ACL

| ACL | Interface et sens | Lignes | Effet |
|---|---|---|---|
| `LAN-POLICY` | `Gi0/0` en `in` | `10 permit icmp any any` | Ping autorisé |
| `LAN-POLICY` | `Gi0/0` en `in` | `20 permit tcp any any eq 80` | HTTP autorisé |
| `LAN-POLICY` | `Gi0/0` en `in` | `30 permit tcp any any eq 443` | HTTPS autorisé |
| `LAN-POLICY` | `Gi0/0` en `in` | `40 deny ip any any log` | Tout le reste refusé |
| `ANTI-SPOOF` | `Gi0/1` en `in` | `10 deny ip 192.168.10.0 0.0.0.255 any` | Usurpation du LAN bloquée |
| `ANTI-SPOOF` | `Gi0/1` en `in` | `20 deny ip 10.0.0.0 0.255.255.255 any` | Source privée classe A bloquée |
| `ANTI-SPOOF` | `Gi0/1` en `in` | `30 deny ip 172.16.0.0 0.15.255.255 any` | Source privée classe B bloquée |
| `ANTI-SPOOF` | `Gi0/1` en `in` | `40 permit ip any any` | Reste autorisé |

## Routes statiques

| Routeur | Commande | Objectif |
|---|---|---|
| R1 | `ip route 0.0.0.0 0.0.0.0 203.0.113.2` | Accès au réseau externe |
| R2 | `ip route 192.168.10.0 255.255.255.0 203.0.113.1` | Retour vers le LAN |
