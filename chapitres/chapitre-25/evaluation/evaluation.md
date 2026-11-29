# Évaluation — Administration IOS avancée

## Questions (10 points)

1. Quelle invite correspond au mode EXEC privilégié ?
2. Quelle commande passe de la configuration globale directement en EXEC privilégié ?
3. Quel filtre affiche uniquement le bloc `interface GigabitEthernet0/0` et ses sous-lignes ?
4. Que signifie l'abréviation PID dans `show inventory` ?
5. Quelle commande affiche l'utilisation CPU sur 5 secondes, 1 minute et 5 minutes ?
6. Quel protocole de découverte est propriétaire Cisco et lequel est standard IEEE ?
7. Quelle commande affiche l'adresse IP annoncée par un voisin CDP ?
8. Où réside `running-config` et où réside `startup-config` ?
9. Quelle commande programme un rechargement dans 10 minutes et comment l'annuler ?
10. À quoi sert `show tech-support` ?

## Corrigé

1. `Routeur#` (ou `NomEquipement#`).
2. `end` (ou `exit` depuis le mode de configuration globale).
3. `show running-config | section interface GigabitEthernet0/0`.
4. Product ID : identifiant du produit, complété par le SN (numéro de série).
5. `show processes cpu`.
6. CDP est propriétaire Cisco ; LLDP est la norme IEEE 802.1AB.
7. `show cdp neighbors detail`.
8. `running-config` est en RAM, `startup-config` est en NVRAM.
9. `reload in 10`, annulable par `reload cancel`.
10. Il regroupe de nombreuses sorties `show` (version, configuration, interfaces, CPU, mémoire, CDP) pour le support.

## Grille de notation sur 20

| Critère | Points |
|---|---|
| 10 questions ci-dessus | 10 |
| TP réalisé : câblage, adressage, inventaire | 3 |
| TP : voisinage CDP/LLDP correctement interprété | 2 |
| TP : sauvegarde et persistance après `reload` validées | 3 |
| Qualité du compte rendu et des commandes `show` citées | 2 |

⚠️ Toute réponse proposant `write erase`, `erase startup-config` ou `reload` sans sauvegarde dans une procédure normale perd 1 point.

## Scénario de dépannage (bonus)

Un technicien rapporte : après intervention sur R1, le PC ne répond plus au `ping 10.10.1.1`. `show cdp neighbors` sur R1 n'affiche aucun voisin et `show ip interface brief` indique `GigabitEthernet0/0` en `administratively down`.

**Questions :** donnez la cause la plus probable, la commande de correction, puis deux vérifications.

**Corrigé attendu :** l'interface a été laissée en `shutdown` lors de la configuration. Correction :

```cisco
R1# configure terminal
R1(config)# interface gigabitEthernet 0/0
R1(config-if)# no shutdown
R1(config-if)# end
R1# show ip interface brief
R1# ping 10.10.1.2
```

Vérifications complémentaires : `show interfaces gigabitEthernet 0/0` (erreurs de couche 2) et `show cdp neighbors` (retour du voisin SW1). Sauvegarder ensuite avec `copy running-config startup-config`.
