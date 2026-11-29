[← 24. Exercices Packet Tracer](24-exercices.md) · [Sommaire](../README.md) · [26. TP final — Réseau d'entreprise multi-sites (Packet Tracer) →](../06-projet-final/26-tp-final.md) · [Corrigés](../05-reference-pratique/corriges-exercices.md)

---

# 25. Pour aller plus loin

**Documentation Cisco**

- [Cisco DevNet](https://developer.cisco.com/) : documentation IOS-XE, API, Ansible, Terraform, Python.
- [Cisco Documentation](https://www.cisco.com/c/en/us/support/index.html) : guides de configuration par plateforme et par version.
- [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer) : téléchargement, activités et tutoriels officiels.
- [Cisco Community](https://community.cisco.com/) : discussions, exemples de configuration, dépannage réel.
- [RFC éditeur](https://www.rfc-editor.org/) : RFC 1122 (TCP/IP), 1918 (IPv4 privé), 4291 (IPv6), 9110 (HTTP).
- [IANA — registre des ports](https://www.iana.org/assignments/service-names-port-numbers/).

**Livres et formations**

- *CCNA 200-301 Official Cert Guide* (Cisco Press) — référence pour les fondations IOS.
- *CCNP Enterprise* : ENCOR, ENARSI — routage, switching, VPN, QoS, HA.
- Cisco Networking Academy : parcours **CCNA Routing and Switching**, **Intro to Routing and Switching**.
- [INE](https://ine.com/) et [Boson](https://www.boson.com/) pour les labs et examens blancs.

**Au-delà de Packet Tracer**

Packet Tracer est excellent pour apprendre, mais il simule une partie des fonctionnalités. Pour aller plus loin :

- **GNS3** ou **EVE-NG** : vraies images IOS/IOS-XE, ASA/FTD, MikroTik, Juniper — topologies plus grandes.
- **Cisco CML** (Cisco Modeling Labs) : environnement officiel payant, très proche de la production.
- **Wireshark** : analyse de trafic réelle, complément du mode Simulation de Packet Tracer.
- Limitations à connaître dans Packet Tracer : BGP simplifié, pas de vrai pare-feu ASA/FTD complet, DHCPv6 partiel, pas de VXLAN/eBPF, QoS et VPN partiels selon les versions.

**Entraînement**

- Refaites le [TP final](../06-projet-final/26-tp-final.md) sans les corrigés, puis changez le plan d'adressage et les protocoles (EIGRP à la place d'OSPF, par exemple).
- Créez une panne volontaire dans chaque lab : route manquante, ACL trop large, trunk mal autorisé, helper DHCP absent, tunnel GRE sans `no shutdown`.
- Chronométrez-vous sur la checklist de vérification du TP final : c'est un bon exercice d'examen.

**Parcours suggérés**

- **CCNA / CCNP Enterprise** : switching avancé, OSPF multi-domaines, BGP, QoS, VPN, IPv6.
- **Sécurité** : ASA/FTD, IPSec/IKEv2, ZBFW, 802.1X, TrustSec, CyberSecOps.
- **Datacenter** : VXLAN EVPN, ACI, NX-OS, Nexus, stockage iSCSI/FC.
- **WAN / SD-WAN** : DMVPN, GET VPN, Viptela, MPLS-VPN, SD-WAN Cisco.
- **DevOps réseau** : Ansible `cisco.ios`, Python Netmiko/Napalm, Terraform, Git, CI pour la configuration réseau.
- **Certifications** : CCNA, CCNP Enterprise, CCIE Enterprise Infrastructure, DevNet Associate.

---

[← 24. Exercices Packet Tracer](24-exercices.md) · [Sommaire](../README.md) · [26. TP final — Réseau d'entreprise multi-sites (Packet Tracer) →](../06-projet-final/26-tp-final.md) · [Corrigés](../05-reference-pratique/corriges-exercices.md)
