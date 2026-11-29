# Corrigés détaillés — Archivage et cohérence

## Corrigé 1 — Paramètres d'archive

Deux causes : le dossier `flash:configs` n'existe pas (`mkdir flash:configs` est nécessaire) ou la copie a été faite vers une autre destination que `startup-config` ; `write-memory` ne réagit qu'à l'enregistrement de la configuration. Vérifier avec `show archive` et `dir flash:configs`. Snapshot manuel :

```cisco
R1# archive config
R1# show archive
```

Si `path` n'a jamais été défini, IOS refuse `archive config` : le message rappelle que `path` est obligatoire.

## Corrigé 2 — Lire une différence

Entre `R1-1` et `R1-2` :

- la description de `GigabitEthernet0/0` est passée de `LAN - vers SW1 g0/1` à `LAN - version 2` (ligne `-` puis ligne `+`) ;
- `no ip redirects` a été ajouté dans `R1-2` (ligne préfixée `+`).

C'est donc la version `R1-2` qui contient `no ip redirects`. Les lignes `-` décrivent la version de gauche, les lignes `+` la version de droite.

## Corrigé 3 — Restauration ou fusion

```cisco
R1# configure replace flash:configs/R1-1 force
```

`configure replace` calcule les différences entre la configuration courante et le fichier cible, puis applique les ajouts **et les suppressions** : Loopback9 disparaît. `copy flash:configs/R1-1 running-config` est une fusion : les lignes absentes du fichier, comme Loopback9, restent en place. Pour une vraie restauration, utiliser `configure replace`, éventuellement précédé de `configure terminal revert timer 5` pour un retour automatique si le résultat est mauvais.

## Corrigé 4 — Conventions et modèle

```cisco
! MODELE ROUTEUR - site 7 - version 1.0
hostname R7                       ! R + numero de site
enable secret <SECRET_LOCAL>      ! valeur propre au site, jamais en clair
service password-encryption
!
interface Loopback0               ! administration /32 du site 7
 description ADMIN - ne pas supprimer
 ip address 10.255.0.7 255.255.255.255
!
interface GigabitEthernet0/0      ! LAN du site 7
 description LAN - vers SW-A7 g0/1
 ip address 10.7.1.1 255.255.255.0
 no shutdown
!
line vty 0 4                      ! acces distant - a adapter selon la politique
 login local
 transport input ssh
!
archive
 log config
  hidekeys
  logging enable
 path flash:configs/R7
 write-memory
end
```

Les valeurs propres au site sont le numéro `7`, l'adresse d'administration, l'adresse LAN et le nom du switch voisin.

## Corrigé 5 — Contrôle avant déploiement

| Commande | Apport |
|---|---|
| `show running-config \| section interface` | état réel des blocs d'interface |
| `show running-config \| include hostname\|secret\|ip address` | valeurs clés en une sortie |
| `show ip interface brief` | état `up/up` des interfaces |
| `show archive config differences` | écart précis entre version archivée et configuration courante |

Une ligne `-` sur une ACL signale une suppression prévue par le modèle. Avant d'appliquer, vérifier dans le plan de sécurité que cette ligne doit disparaître ; sinon corriger le modèle. Ne jamais déployer une différence non expliquée, et sauvegarder l'état initial avec `archive config` avant l'application.
