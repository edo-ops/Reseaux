# Concepts — DHCP et DNS avec Cisco IOS et Packet Tracer

## 1. Deux services complémentaires

DHCP (*Dynamic Host Configuration Protocol*) attribue automatiquement une adresse IP, un masque, une passerelle, un serveur DNS et une durée de bail. Il utilise UDP : port 67 côté serveur, port 68 côté client. DNS (*Domain Name System*) traduit un nom de domaine en adresse IP ; il utilise UDP ou TCP sur le port 53.

## 2. La séquence DORA

| Phase | Message | Émetteur | Contenu essentiel |
|---|---|---|---|
| 1 | DHCP Discover | Client | Broadcast à la recherche d'un serveur |
| 2 | DHCP Offer | Serveur | Proposition d'adresse, masque, passerelle, DNS |
| 3 | DHCP Request | Client | Acceptation de l'offre choisie |
| 4 | DHCP ACK | Serveur | Confirmation et durée de bail |

⚠️ Discover et Request sont des broadcasts limités : ils ne traversent pas un routeur sans relais. Le client n'utilise l'adresse proposée qu'après réception de l'ACK.

## 3. Le pool DHCP Cisco IOS

| Commande ou paramètre | Fonction |
|---|---|
| `ip dhcp excluded-address` | Réserve une plage avant création du pool |
| `ip dhcp pool NOM` | Crée le pool et entre en mode configuration |
| `network x.x.x.x y.y.y.y` | Définit le réseau et le masque distribués |
| `default-router` | Passerelle transmise aux clients |
| `dns-server` | Adresse du serveur DNS transmise aux clients |
| `domain-name` | Suffixe ajouté aux noms courts |
| `lease` | Durée du bail en jours, heures, minutes |

⚠️ Exclure systématiquement la passerelle, l'adresse du serveur DNS et les adresses réservées. Avant d'attribuer une adresse, IOS vérifie l'absence de conflit par ARP et range l'adresse dans `show ip dhcp conflict` si un hôte répond.

## 4. Le relais DHCP

Quand le serveur est sur un autre segment, le broadcast DORA s'arrête à l'interface du routeur. La commande `ip helper-address`, placée sur l'interface **côté client**, transforme les messages DHCP en paquets unicast à destination du serveur. Le paquet relais conserve l'adresse du réseau client, ce qui permet au serveur de choisir le bon pool.

| Situation | Comportement |
|---|---|
| Serveur et client sur le même VLAN | Aucun relais nécessaire |
| Serveur distant | `ip helper-address` sur l'interface du VLAN client |
| Relais oublié | Discover jamais reçu par le serveur, aucun bail |

⚠️ Le relais ne crée pas de pool : le serveur doit déjà connaître le réseau client et une route de retour doit exister.

## 5. Résolution DNS et serveur Packet Tracer

Un enregistrement de type `A` associe un nom (par exemple `www.reseau.local`) à une IPv4. Dans Packet Tracer, l'onglet *Services* d'un `Server-PT` permet d'activer le service DNS et de saisir ces enregistrements. Le routeur utilise `ip name-server` pour interroger ce serveur et `ip domain-name` pour compléter les noms courts. Le résultat est consultable avec `show hosts`, qui affiche le cache et la durée de vie des entrées.

## 6. Commandes d'observation

| Commande | Information obtenue |
|---|---|
| `show ip dhcp binding` | Baux actifs, adresses MAC et expiration |
| `show ip dhcp pool` | Réseau, passerelle, DNS et nombre de baux |
| `show ip dhcp conflict` | Adresses détectées en conflit |
| `show hosts` | Cache DNS du routeur |
| `show running-config \| section dhcp` | Paramètres DHCP en configuration |

## 7. ⚠️ Erreurs fréquentes

- Oublier `ip dhcp excluded-address` : le routeur peut s'attribuer sa propre adresse.
- Saisir `dns-server` avec une adresse non routable depuis le client.
- Configurer `ip helper-address` côté serveur plutôt que côté client.
- Taper `nslookup` avant d'avoir ajouté l'enregistrement `A` sur le serveur PT.
