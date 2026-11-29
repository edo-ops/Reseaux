# 16. Concepts — NAT et PAT

## 16.1 Pourquoi traduire les adresses ?

Le NAT (Network Address Translation, RFC 1631) permet à un réseau privé RFC 1918 d'accéder à Internet en traduisant ses adresses IP en adresses publiques. Cisco IOS distingue deux côtés : `inside` (LAN privé) et `outside` (WAN public). Une traduction apparaît lorsqu'un paquet traverse une paire d'interfaces marquées et correspond à une règle.

| Notion | Définition | Exemple |
|---|---|---|
| Inside local | Adresse privée vue sur le LAN | `192.168.10.10` |
| Inside global | Adresse publique vue sur Internet | `203.0.113.1` |
| Outside global | Adresse publique du serveur distant | `198.51.100.10` |
| Outside local | Adresse du serveur distant vue depuis le LAN | `198.51.100.10` |

⚠️ Les adresses `192.168.10.0/24` ne sont pas routables sur Internet. Sans traduction, les réponses des serveurs publics ne peuvent pas revenir vers les postes.

## 16.2 Les trois modes de traduction

| Mode | Correspondance | Cas d'usage typique |
|---|---|---|
| NAT statique | 1 privée \| 1 publique, permanente et bidirectionnelle | Publication d'un serveur HTTP |
| NAT dynamique | 1 privée \| 1 publique prise dans un pool | Accès Internet de quelques postes |
| PAT (overload) | Plusieurs privées \| 1 publique, différenciées par le port | LAN entier derrière une seule adresse |

Le PAT réécrit aussi le port source. La session est identifiée par la clé (adresse globale, port global, protocole). Une seule adresse publique permet ainsi des milliers de sessions simultanées, chaque protocole disposant d'environ 65 000 ports.

## 16.3 Vocabulaire essentiel

- **Pool** : plage d'adresses publiques réservées au NAT dynamique.
- **ACL de traduction** : liste qui sélectionne le trafic à traduire ; `permit` signifie « traduire ».
- **Overload** : mot clé qui transforme la règle en PAT.
- **Translation** : entrée de la table NAT consultable avec `show ip nat translations`.
- **Timeout** : durée de vie d'une entrée inactive, supprimée automatiquement après expiration.

⚠️ Une ACL passée à `ip nat inside source list` ne filtre pas le trafic : elle désigne les réseaux à traduire. Le filtrage appartient à l'ACL appliquée par `ip access-group` (chapitre 17).

## 16.4 Sens du trafic et ordre des opérations

1. Paquet sortant : routage → interface reconnue `inside` → recherche d'une correspondance → traduction → sortie par l'interface `outside`.
2. Paquet entrant : arrivée sur l'interface `outside` → recherche de l'entrée inverse → traduction de l'adresse destination → routage vers le LAN.
3. Le NAT statique accepte les connexions initiées depuis l'extérieur, car la correspondance existe en permanence.
4. Le PAT dynamique n'accepte un retour que si une session a d'abord été ouverte depuis l'intérieur.

⚠️ Avec `ip nat inside source list ... interface ... overload`, l'adresse de l'interface WAN sert d'adresse globale : aucun pool n'est nécessaire lorsque cette adresse est fixe.

## 16.5 Limites et précautions

| Limite | Conséquence concrète |
|---|---|
| Ports PAT épuisés | Les nouvelles sessions ne démarrent plus |
| Protocole sans port (ICMP) | Sessions différenciées par l'identifiant ICMP |
| Changement d'adresse WAN | Anciennes traductions à purger manuellement |
| Service interne non publié | Connexion entrante impossible avec le seul PAT |
| Routage absent | Paquets traduits mais jamais envoyés au bon saut suivant |

## 16.6 Récapitulatif

Le NAT statique publie un service, le NAT dynamique emprunte une adresse dans un pool et le PAT mutualise une seule adresse publique. Dans le TP, R1 traduit le LAN `192.168.10.0/24` vers son interface WAN `203.0.113.1` et publie le serveur Packet Tracer en HTTP sur le port externe 8080.
