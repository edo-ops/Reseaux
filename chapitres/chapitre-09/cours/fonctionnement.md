# STP et RSTP — fonctionnement

## 1. Élection du root bridge
Chaque commutateur émet des BPDU contenant son Bridge ID et le coût vers la racine qu'il connaît. Le Bridge ID le plus faible gagne ; les autres commutateurs se synchronisent sur cette racine.

```cisco
SW1(config)# spanning-tree vlan 1 priority 4096
SW2(config)# spanning-tree vlan 1 priority 8192
SW1# show spanning-tree vlan 1
```

⚠️ La priorité doit être un multiple de 4096. `spanning-tree vlan 1 root primary` fixe automatiquement 24576 (ou moins si un autre commutateur a une priorité plus basse).

## 2. Élection des ports
1. Le root port est le port avec le coût le plus faible vers la racine ; en cas d'égalité, on compare l'ID du voisin puis l'identifiant du port.
2. Sur chaque segment, le commutateur offrant le coût le plus faible vers la racine désigne son port comme designated.
3. Les ports restants deviennent alternate (RSTP) ou blocked (STP) : ils écoutent les BPDU sans transférer les trames utilisateur.

## 3. Activation de RSTP
```cisco
SW1(config)# spanning-tree mode rapid-pvst
SW2(config)# spanning-tree mode rapid-pvst
SW3(config)# spanning-tree mode rapid-pvst
SW1# show spanning-tree summary
```

Le mode doit être identique sur tous les commutateurs d'un même domaine de couche 2. Mélanger `pvst` et `rapid-pvst` ralentit la convergence globale.

## 4. Ports d'accès et BPDU Guard
```cisco
SW1(config)# interface GigabitEthernet0/3
SW1(config-if)# spanning-tree portfast
SW1(config-if)# spanning-tree bpduguard enable
SW1(config-if)# exit
SW1(config)# spanning-tree portfast default
SW1(config)# spanning-tree portfast bpduguard default
```
La forme globale applique le comportement à tous les ports d'accès ; la forme par interface reste utile pour un port précis.

⚠️ `portfast` uniquement sur un port connecté à un poste final. Un trunk ou un lien vers un commutateur ne doit jamais être edge.

## 5. Coût et convergence
```cisco
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# spanning-tree cost 10
SW1(config-if)# end
SW1# show spanning-tree interface GigabitEthernet0/1
```
Augmenter le coût d'un lien le rend moins attractif : c'est un moyen de choisir le chemin actif sans changer la racine.

## 6. Vérifications essentielles
| Commande | Information |
|---|---|
| `show spanning-tree` | Racine, Bridge ID, rôles et états des ports |
| `show spanning-tree vlan 1` | Détail pour un VLAN donné |
| `show spanning-tree summary` | Mode STP actif et compteurs |
| `show spanning-tree interface g0/2` | Rôle et état d'un port, coût et BPDU |

```cisco
SW3# show spanning-tree vlan 1
SW3# show spanning-tree interface GigabitEthernet0/2
```

## 7. Comportement après coupure
Si le lien vers la racine tombe, le port alternate d'un commutateur devient root port et passe en forwarding. En RSTP, la transition est immédiate si le lien est point-to-point et le port déjà synchronisé ; en 802.1D, il faut attendre `max age` puis deux fois `forward delay`.

| Situation | Action STP/RSTP |
|---|---|
| Coupure du lien root | Alternate promu root port |
| Réapparition du lien | Recalcul, retour à l'état bloqué ou forwarding selon le coût |
| Réception d'un BPDU supérieur sur un port edge | BPDU Guard désactive le port |

⚠️ Après validation, pensez à `copy running-config startup-config` sur les trois commutateurs.
