[← 14. VPN : GRE et IPsec site-à-site](14-vpn.md) · [Sommaire](../README.md) · [16. TLS, PKI et certificats →](16-tls-pki.md)

---

# 15. Attaques réseau et durcissement

## 15.1 Cadre et méthode

⚠️ Ne testez que sur un équipement vous appartenant ou avec une autorisation écrite (périmètre, durée, contacts). En France, l'accès non autorisé est réprimé par l'article 323-1 du Code pénal ; une capture de trafic engage la vie privée. En cours, travaillez uniquement dans Packet Tracer.

La démarche défensive est : réduire la surface (ports, services, CDP), authentifier les pairs (port-security, DHCP snooping), filtrer les sources (ACL anti-spoofing) puis observer (`show` et Syslog).

## 15.2 `switchport port-security`

Sur un port d'accès 2960, `switchport port-security` limite le nombre d'adresses MAC autorisées. La séquence complète est `switchport mode access`, `switchport port-security`, `switchport port-security maximum 1`, `switchport port-security mac-address sticky` (la première MAC apprise devient permanente dans la running-config).

Le mode de violation se choisit avec `switchport port-security violation protect|restrict|shutdown` : `protect` ignore silencieusement, `restrict` journalise et compte, `shutdown` désactive le port (`errdisabled`). ⚠️ Commencez par `restrict` : un `shutdown` sur le port d'administration vous coupe l'accès. Vérifiez avec `show port-security interface Fa0/1` et `show port-security address`.

## 15.3 DHCP snooping et DAI

Un serveur DHCP *rogue* distribue une passerelle et un DNS contrôlés par l'attaquant. `ip dhcp snooping` avec `ip dhcp snooping vlan 10` transforme les ports d'accès en *untrusted* : seules les réponses des ports déclarés `ip dhcp snooping trust` (uplink ou serveur légitime) sont acceptées.

`ip arp inspection vlan 10` (DAI) vérifie chaque ARP par rapport à la base de liaisons DHCP ; `ip arp inspection trust` marque les ports de confiance. Contrôles : `show ip dhcp snooping binding` et `show ip arp inspection`. ⚠️ Sans liaison DHCP valide, un poste en IP statique peut être bloqué par la DAI.

## 15.4 Durcissement du routeur

`service password-encryption` obscurecit les mots de passe de la configuration (chiffrement faible, type 7) : utilisez surtout `enable secret` et `username admin secret Cisco123`, qui stockent un hash robuste. `login block-for 120 attempts 3 within 60` verrouille les logins 120 secondes après 3 échecs en une minute.

Pour SSH : `ip domain-name tp.lan`, `crypto key generate rsa modulus 1024`, `ip ssh version 2`, puis sous `line vty 0 4` : `login local` et `transport input ssh`. ⚠️ Après `crypto key zeroize rsa` ou un `transport input ssh` mal tapé, la session SSH en cours peut rester ouverte mais toute reconnexion échoue : gardez la console.

`no cdp enable` sur les ports d'accès (ou `no cdp run` globalement) évite de publier le modèle d'équipement et les VLAN sur un port accessible à un visiteur.

## 15.5 ACL anti-spoofing

Sur l'interface vers Internet, refusons une adresse source qui ne peut pas venir de ce réseau : `deny ip 192.168.10.0 0.0.0.255 any`, `deny ip 10.0.0.0 0.255.255.255 any`, `deny ip 127.0.0.0 0.255.255.255 any`, puis `permit ip any any`. L'ACL s'applique en **in** sur le WAN, jamais sur le LAN (chapitre 13).

## 15.6 Lab Packet Tracer

**Topologie** : R1 (2911) `G0/0 = 192.168.10.1/24` vers SW1 (2960) ; PC1 en `Fa0/1` et PC2 en `Fa0/2` (rôle « attaquant ») sur le VLAN 10 ; `G0/1 = 203.0.113.1/30` vers Server1 `203.0.113.2` qui simule Internet. R1 sert de DHCP pour les PC.

Configuration complète de R1 (console ouverte) :

```bash
configure terminal
hostname R1
service password-encryption
enable secret Cisco123
username admin secret Cisco123
login block-for 120 attempts 3 within 60
ip domain-name tp.lan
crypto key generate rsa modulus 1024
ip ssh version 2
ip dhcp excluded-address 192.168.10.1
ip dhcp pool LAN
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
interface GigabitEthernet0/0
 ip address 192.168.10.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/1
 ip address 203.0.113.1 255.255.255.252
 no shutdown
ip access-list extended WAN_IN
 deny ip 192.168.10.0 0.0.0.255 any
 deny ip 10.0.0.0 0.255.255.255 any
 deny ip 127.0.0.0 0.255.255.255 any
 permit ip any any
interface GigabitEthernet0/1
 ip access-group WAN_IN in
line vty 0 4
 login local
 transport input ssh
write memory
```

Configuration complète de SW1 :

```bash
configure terminal
hostname SW1
vlan 10
interface range Fa0/1-3
 switchport mode access
 switchport access vlan 10
interface Gi0/1
 switchport mode access
 switchport access vlan 10
 ip dhcp snooping trust
 ip arp inspection trust
ip dhcp snooping
ip dhcp snooping vlan 10
ip arp inspection vlan 10
interface Fa0/1
 switchport port-security
 switchport port-security maximum 1
 switchport port-security mac-address sticky
interface Fa0/2
 switchport port-security
 switchport port-security violation restrict
 no cdp enable
write memory
```

Vérifications et résultats attendus après que PC1 a obtenu son adresse :

```text
SW1# show port-security interface Fa0/1
Port Security              : Enabled
Violation Mode             : Restrict
Current MAC Count          : 1
SW1# show ip dhcp snooping binding
MacAddress     IpAddress        Lease  Type   VLAN  Interface
000B.BE12.34AB 192.168.10.10    86400  dhcp   10    Fa0/1
R1# show ip interface GigabitEthernet0/1 | include access list
  Inbound access list is WAN_IN
PC1> ping 203.0.113.2
Success rate is 100 percent (5/5)
```

## 15.7 Réponse à incident

| Symptôme | Cause probable | Vérification |
|---|---|---|
| Port désactivé (`errdisabled`) | Violation de port-security en mode `shutdown` | `show port-security interface` |
| PC sans adresse IP | DHCP snooping sans port `trust` | `show ip dhcp snooping binding` |
| ARP incohérent | DAI absente ou poste en IP statique | `show ip arp inspection` |
| Trafic externe spoofé accepté | ACL anti-spoofing en `out` au lieu de `in` | `show ip interface GigabitEthernet0/1` |

Après correction, `clear errdisable interface` ou `shutdown`/`no shutdown` sur le port, puis rejouez le `ping` : la sécurité ne doit jamais empêcher un usage légitime sans explication dans le compte rendu.

---

[← 14. VPN : GRE et IPsec site-à-site](14-vpn.md) · [Sommaire](../README.md) · [16. TLS, PKI et certificats →](16-tls-pki.md)
