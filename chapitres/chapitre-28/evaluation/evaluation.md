# 28. Évaluation du projet — grille sur 100 points

## 1. Grille de notation

| Critère | Points | Preuve attendue |
|---|---|---|
| Analyse et cahier des charges | 10 | Exigences E1 à E8 reformulées, chacune avec un test |
| Topologie et câblage Packet Tracer | 10 | `.pkt` ouvert, ports conformes, LEDs vertes, schéma fourni |
| Plan d'adressage | 10 | VLAN, passerelles, DHCP, WAN, serveurs sans doublon ni oubli |
| Configuration couche 2 et inter-VLAN | 15 | `show vlan brief`, `show interfaces trunk`, ping inter-VLAN |
| DHCP, DNS et HTTP | 15 | `show ip dhcp binding`, `nslookup`, page HTTP affichée |
| OSPF et route par défaut | 10 | `show ip ospf neighbor FULL`, `show ip route ospf` sur R-ISP |
| NAT/PAT | 10 | `show ip nat translations` avec `10.0.0.1` comme adresse globale |
| ACL et sécurité | 10 | Refus PC2 + compteurs `show access-lists 101` qui augmentent |
| Documentation et sauvegarde | 5 | Configs commentées, `show` collés, `startup-config` présent |
| Soutenance et explication | 5 | Réponses justes aux questions ci-dessous |

⚠️ Un projet dont le `.pkt` n'est pas sauvegardé perd automatiquement 10 points sur la topologie. Une configuration copiée sans explication personnelle plafonne à 3/5 en soutenance.

Seuil de validation des compétences : **70/100** et au moins 6/10 à la sécurité.

## 2. Questions de soutenance avec corrigé

1. **Pourquoi l'interface Gi0/0 n'a-t-elle pas d'adresse IP ?** Parce qu'elle est trunk : les adresses sont portées par `Gi0/0.10` et `Gi0/0.20`, une par VLAN. Une IP sur le physical interface mélangerait les domaines.
2. **Que se passe-t-il si le VLAN 30 n'est pas ajouté à `switchport trunk allowed vlan` ?** Les trames VLAN 30 sont droppées sur le lien trunk : le PC obtient éventuellement une adresse via un autre port mais ne rejoint jamais sa passerelle.
3. **Comment IOS attribue-t-il une adresse à PC2 ?** DÉCOVER (broadcast) → OFFER (DHCPOFFER du pool VLAN20) → REQUEST → ACK ; la passerelle, le DNS et le domaine viennent des options 003, 006 et 015 du pool.
4. **Pourquoi `passive-interface` sur les sous-interfaces ?** Pour annoncer le réseau dans OSPF sans envoyer de Hello à des postes qui ne sont pas des routeurs, tout en évitant qu'un voisinage fantôme perturbe la base de données LSDB.
5. **Quelle différence entre NAT statique et PAT ?** Le NAT statique mappe une adresse privée vers une adresse publique (1 pour 1) ; le PAT (`overload`) mappe plusieurs privées vers une seule publique en distinguant les flux par le port source.
6. **Pourquoi l'ACL 101 est-elle appliquée en sortie de `Gi0/0.20` ?** C'est le point où les paquets des invités entrent dans le VLAN 10 : filtrer là évite de bloquer les réponses légitimes du serveur et économise le traitement sur les autres sous-interfaces.
7. **Que fait exactement la ligne `permit ip any any` ?** Elle autorise tout le trafic restant, notamment les ping inter-VLAN ; sans elle, le deny implicite final bloquerait aussi les flux autorisés par le cahier des charges.
8. **Comment vérifier que la route par défaut est bien distribuée à R-ISP ?** Sur R-ISP, `show ip route` doit contenir `O*E2 0.0.0.0/0 via 10.0.0.1` après `default-information originate` sur R1.
9. **Un PC ping 192.168.10.53 mais `nslookup` échoue : que regardez-vous ?** La config du service DNS sur le serveur PT (enregistrement A présent, service actif), puis l'option `dns-server` du pool DHCP sur le PC avec `ipconfig /all`.
10. **Quel ordre respectez-vous pour diagnostiquer un échec HTTP ?** Ping de la passerelle (couche 3), ping du serveur (couche 3), test DNS (couche 7), verrou serveur HTTP actif (service), compteurs ACL 101 (filtrage), enfin `show ip nat translations` si la cible est externe.

## 3. Scénario de dépannage

**Symptôme.** PC2 ping `192.168.20.1` et `192.168.10.1`, mais `http://192.168.10.80` échoue. PC1 accède normalement au même site. `show access-lists 101` affiche `deny tcp 192.168.20.0 0.0.0.255 host 192.168.10.80 eq 80 (0 matches)`.

**Questions.** (a) Quelle est la cause ? (b) Quelle commande confirme l'application de l'ACL ? (c) Que faire si les compteurs restent à zéro ?

**Corrigé attendu.** (a) Ce n'est **pas** l'ACL : zéro correspondance signifie qu'aucun paquet ne l'a traversée. La cause probable est le service HTTP désactivé sur le serveur PT, un login HTTP mal configuré, ou un client PC2 qui résout le nom vers une autre adresse. (b) `show ip interface GigabitEthernet0/0.20` doit afficher `Outgoing access list is 101` ; `show running-config | section interface GigabitEthernet0/0.20` confirme `ip access-group 101 out`. (c) Vérifier le service HTTP sur le serveur, tester depuis PC2 en IP plutôt qu'en nom (`http://192.168.10.80`), et vérifier `show ip dhcp binding` pour confirmer que PC2 appartient bien au VLAN 20. Si le test réussit en IP mais échoue en nom, corriger l'entrée DNS du serveur PT, pas l'ACL.
