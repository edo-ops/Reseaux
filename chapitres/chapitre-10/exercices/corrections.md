# Corrigés — Chapitre 10 : EtherChannel et agrégation de liens

## Corrigé 1 — Modes de négociation

Le mode `passive` se contente d'écouter les PDUs LACP : il ne les initie jamais. Si les deux extrémités sont `passive`, aucun PDU n'est émis et aucun canal ne peut être formé. Deux corrections possibles :

```cisco
SW1(config)# interface range FastEthernet0/1 - 2
SW1(config-if-range)# channel-group 1 mode active
```

avec `mode active` ou `mode passive` sur SW2 (au moins un côté doit être `active`). Autre solution : `mode on` des deux côtés, mais cette option désactive la négociation et masque les erreurs de câblage : elle est déconseillée.

## Corrigé 2 — Exigences de cohérence

Trois paramètres doivent être identiques : la vitesse et le duplex, le mode de commutation (*access* ou *trunk*), la liste des VLAN autorisés avec le VLAN natif. La MTU et les options de sécurité doivent aussi concorder. La correction s'applique sur l'interface logique, jamais sur les membres :

```cisco
SW1(config)# interface Port-channel 1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk native vlan 99
SW1(config-if)# switchport trunk allowed vlan 10,99
```

Les membres physiques héritent de ces paramètres dès leur rattachement au canal. Le port resté en `access` est alors réaligné et quitte l'état `suspended`.

## Corrigé 3 — Équilibrage de charge

`port-channel load-balance src-dst-ip` hache les adresses IP source et destination pour choisir un membre. Le hachage est effectué **par flot** : tous les paquets d'un même dialogue utilisent le même membre, afin d'éviter la réorganisation des trames. Avec un seul flux TCP, tout le trafic reste sur un lien de 100 Mbit/s ; l'autre membre reste inutilisé. L'agrégation augmente la bande passante globale lorsque plusieurs flots distincts sont présents, pas la bande passante d'un flot unique.

## Corrigé 4 — Lecture de sortie

- `Po1(SU)` : le canal 1 est un canal de couche 2, *In use*, donc opérationnel.
- `LACP` : le protocole de négociation est LACP (IEEE 802.1AX).
- `Fa0/1(P)` : le port est membre actif du canal (*in port-channel*).
- `Fa0/2(D)` : le membre est *down* (câble débranché, port en `shutdown` ou liaison coupée).
- Action : rétablir le câble ou taper `no shutdown` sur `Fa0/2`, puis relancer `show etherchannel summary` pour vérifier le retour en `(P)`.

## Corrigé 5 — Coupure et STP

Sans EtherChannel, STP bloque un des deux ports pour supprimer la boucle. Si le câble actif tombe, le port bloqué doit passer en *forwarding* : la convergence STP prend plusieurs secondes et le trafic est interrompu brièvement.

Avec un EtherChannel LACP, STP ne voit qu'un seul lien logique. Lors de la coupure d'un membre, LACP retire ce port du canal et le trafic continue immédiatement sur le membre restant, sans recalcul STP. La vérification se fait avec :

```cisco
SW1# show etherchannel summary
SW1# show interfaces port-channel 1
```

`Po1(SU)` doit rester affiché, avec un seul membre `(P)` et l'autre `(D)` ou absent.
