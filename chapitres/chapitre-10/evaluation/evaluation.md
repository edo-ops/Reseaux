# Évaluation — Chapitre 10 : EtherChannel et agrégation de liens

## Questions (10 points)

1. Quel est l'avantage principal d'un EtherChannel du point de vue de STP ?
2. Quelle norme définit LACP et quel préfixe IOS correspond à un port configuré en `mode active` ?
3. Pourquoi la combinaison `passive` / `passive` ne forme-t-elle jamais de canal ?
4. Citer deux paramètres qui doivent être cohérents entre les membres d'un même canal.
5. Quelle est la différence entre `mode on` et `mode active` ?
6. Sur quelle interface faut-il configurer le trunk d'un canal de switch : le membre physique ou `Port-channel 1` ?
7. Que signifie `(SU)` dans la sortie de `show etherchannel summary` ?
8. Pourquoi un unique flux TCP ne peut-il pas utiliser toute la bande d'un canal à deux membres ?
9. Quelle commande permet de modifier l'algorithme de répartition du trafic ?
10. Quelle commande affiche les compteurs et les erreurs de l'interface logique du canal ?

## Scénario de dépannage (10 points)

Un administrateur a relié SW1 et SW2 avec deux câbles sur `Fa0/1` et `Fa0/2`. Après configuration, `show etherchannel summary` affiche :

```text
1      Po1(SD)        LACP        Fa0/1(s) Fa0/2(s)
```

Les PC connectés de part et d'autre ne communiquent pas. Décrire la démarche de dépannage : informations à vérifier, causes possibles et commandes IOS à employer pour corriger la situation.

## Corrigé des questions

1. STP voit un seul lien logique : aucun port membre n'est bloqué et aucun recalcul n'est nécessaire lors de la coupure d'un membre.
2. LACP est défini par IEEE 802.1AX (initialement 802.3ad) ; le préfixe est `Po` (par exemple `Po1`).
3. Le mode `passive` répond à des PDUs mais ne déclenche aucun envoi : si personne n'initie, aucun PDU n'existe et la négociation échoue.
4. Vitesse, duplex, mode *access*/*trunk*, VLAN autorisés, VLAN natif, MTU : deux suffisent.
5. `on` impose le canal sans négociation ; `active` envoie des PDUs LACP et vérifie la cohérence avec le partenaire.
6. Sur `Port-channel 1` : les membres héritent de sa configuration.
7. `S` signifie couche 2 (*Layer2*), `U` signifie *In use* : le canal est opérationnel.
8. Le hachage est par flot : toutes les trames d'un même dialogue suivent le même membre.
9. `port-channel load-balance src-dst-ip` (ou une autre clé acceptée : `src-mac`, `dst-ip`, etc.).
10. `show interfaces port-channel 1`.

## Corrigé du scénario

- `Po1(SD)` indique un canal *down* : aucun membre n'est dans le canal, les deux ports sont `suspended`.
- Vérifier la négociation avec `show etherchannel detail` et l'état physique avec `show interfaces status` : rechercher des vitesses, duplex, VLAN ou modes différents.
- Contrôler que les deux extrémités utilisent le même numéro de canal et au moins un côté en `channel-group 1 mode active` ; deux ports en `passive` expliquent l'échec.
- Appliquer la configuration sur `Port-channel 1` : `switchport mode trunk`, `switchport trunk allowed vlan 10,99`, puis `no shutdown`.
- Si un port est passé en `err-disabled`, corriger la cause et exécuter `shutdown` puis `no shutdown` sur le membre.
- Contrôler enfin avec `show etherchannel summary` : l'objectif est `Po1(SU)` avec `Fa0/1(P)` et `Fa0/2(P)`. Le ping entre PC doit alors réussir.

## Grille de notation sur 20

| Élément | Points |
|---|---|
| Questions 1 à 5 | 5 × 1 = 5 |
| Questions 6 à 10 | 5 × 1 = 5 |
| Scénario : analyse de `Po1(SD)` et `(s)` | 3 |
| Scénario : causes possibles et cohérence des ports | 3 |
| Scénario : commandes de correction et vérification finale | 4 |
| **Total** | **20** |
