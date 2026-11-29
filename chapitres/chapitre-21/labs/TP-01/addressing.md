# TP-01 — Plan d'adressage et paramètres TLS

## Adresses IPv4

| Équipement | Interface | IPv4 | Masque | Passerelle | Rôle |
|---|---|---|---|---|---|
| R1 | GigabitEthernet0/1 | 192.168.10.1 | 255.255.255.0 | non définie | passerelle et serveur HTTPS |
| S1 | VLAN 1 | 192.168.10.2 | 255.255.255.0 | 192.168.10.1 | gestion du commutateur |
| PC | FastEthernet0 | 192.168.10.10 | 255.255.255.0 | 192.168.10.1 | navigateur client |
| Serveur | FastEthernet0 | 192.168.10.20 | 255.255.255.0 | 192.168.10.1 | services HTTPS et FTPS |

## Paramètres cryptographiques du routeur

| Paramètre | Valeur retenue | Commande de référence |
|---|---|---|
| Nom de domaine | `exemple.local` | `ip domain-name exemple.local` |
| Label de clé | `CLE_R1` | `crypto key generate rsa` |
| Taille de clé | 2048 bits | `modulus 2048` |
| Sujet du trustpoint | `CN=R1.exemple.local, O=Formation` | `subject-name` |
| Enregistrement | manuel, en attente de CA | `enrollment terminal` |
| Utilisateur local | `admin`, niveau 15 | `username admin privilege 15 secret` |
| Port HTTPS | 443 | `ip http port 443` |
| Accès en ligne | SSH avec compte local | `transport input ssh` |
| Date de référence | 29 novembre 2026, 10 h 00 | `clock set` |

## Paramètres des services sur le serveur

| Service | Port | Observation attendue |
|---|---|---|
| HTTP | 80 | page par défaut du serveur |
| HTTPS | 443 | page par défaut via TLS |
| FTP | 21 et 20 | liste des utilisateurs autorisés |
| FTPS | 990 en implicite ou 21 en explicite | connexion protégée si l'option est disponible |

⚠️ L'adresse `192.168.10.10` est attribuée au PC et l'adresse `192.168.10.20` au serveur : une duplication d'adresse empêcherait les deux tests HTTPS. ⚠️ L'horloge du routeur doit rester dans la période de validité du certificat pour que le navigateur accepte la connexion sans erreur de date.
