# TP-01 — Plan d'adressage

## Réseau utilisé

| Réseau | Masque | Plage d'hôtes | Adresse de broadcast | Passerelle |
|---|---|---|---|---|
| 192.168.1.0/24 | 255.255.255.0 | 192.168.1.1 à 192.168.1.254 | 192.168.1.255 | Aucune (réseau local) |

## Adressage par équipement

| Équipement | Interface | Adresse IP | Masque | Passerelle par défaut | VLAN |
|---|---|---|---|---|---|
| PC1 | FastEthernet0 | 192.168.1.10 | 255.255.255.0 | Aucune | Aucun (hôte) |
| PC2 | FastEthernet0 | 192.168.1.20 | 255.255.255.0 | Aucune | Aucun (hôte) |
| SW1 | Vlan1 (gestion) | 192.168.1.2 | 255.255.255.0 | Aucune | VLAN 1 |
| SW1 | FastEthernet0/1 | Aucune (couche 2) | — | — | VLAN 1 |
| SW1 | FastEthernet0/2 | Aucune (couche 2) | — | — | VLAN 1 |

## Adresses MAC relevées dans Packet Tracer

| Équipement | Interface | Adresse MAC (exemple) | Type d'entrée sur SW1 |
|---|---|---|---|
| PC1 | FastEthernet0 | 0001.6440.1234 | DYNAMIC sur Fa0/1 |
| PC2 | FastEthernet0 | 0002.1745.5678 | DYNAMIC sur Fa0/2 |
| SW1 | Vlan1 | 00d0.58ee.9abc | Locale au switch |

⚠️ Les adresses MAC affichées ci-dessus sont des exemples : Packet Tracer attribue des adresses différentes selon les instances. Relevez les valeurs réelles affichées par `show mac address-table` et `show arp`.

## Règles à respecter

1. PC1 et PC2 doivent partager le même masque pour être considérés comme voisins sur le lien.
2. L'adresse `192.168.1.2` est réservée à l'interface de gestion `Vlan1` du switch.
3. Le champ passerelle des PC reste vide : une passerelle vers un routeur inexistant provoquerait des timeouts pour les destinations locales.
4. Les entrées de la table MAC sont apprises à partir de l'adresse **source** des trames reçues, jamais de l'adresse destination.
