# Day 3 - Active Directory Communication Protocols

## DNS

DNS resolves names and helps domain clients locate domain
controllers using service records.

Practical command:
ipconfig /all
nslookup google.com


C:\Users\Vasanthan Y>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . : LAPTOP-BC3RRO3M
   Primary Dns Suffix  . . . . . . . :
   Node Type . . . . . . . . . . . . : Mixed
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No

Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter
   Physical Address. . . . . . . . . : 16-B5-CD-40-00-33
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter #2
   Physical Address. . . . . . . . . : 1A-B5-CD-40-00-33
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Ethernet adapter VMware Network Adapter VMnet1:

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : VMware Virtual Ethernet Adapter for VMnet1
   Physical Address. . . . . . . . . : 00-50-56-C0-00-01
   DHCP Enabled. . . . . . . . . . . : No
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::7a44:822:bc1f:b151%22(Preferred)
   IPv4 Address. . . . . . . . . . . : 192.168.125.1(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . :
   DHCPv6 IAID . . . . . . . . . . . : 268456022
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-30-7E-F9-AC-38-A7-46-41-0F-98
   NetBIOS over Tcpip. . . . . . . . : Enabled

Ethernet adapter VMware Network Adapter VMnet8:

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : VMware Virtual Ethernet Adapter for VMnet8
   Physical Address. . . . . . . . . : 00-50-56-C0-00-08
   DHCP Enabled. . . . . . . . . . . : No
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::680e:e4a8:74cf:3ece%5(Preferred)
   IPv4 Address. . . . . . . . . . . : 192.168.61.1(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . :
   DHCPv6 IAID . . . . . . . . . . . : 385896534
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-30-7E-F9-AC-38-A7-46-41-0F-98
   NetBIOS over Tcpip. . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Realtek RTL8852BE WiFi 6 802.11ax PCIe Adapter
   Physical Address. . . . . . . . . : 14-B5-CD-40-00-33
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   IPv6 Address. . . . . . . . . . . : 2401:4900:ccef:a50a:156b:45db:f215:c574(Preferred)
   Temporary IPv6 Address. . . . . . : 2401:4900:ccef:a50a:1f8:3067:9ef5:feb8(Preferred)
   Link-local IPv6 Address . . . . . : fe80::994f:e513:7e78:12ae%9(Preferred)
   IPv4 Address. . . . . . . . . . . : 10.48.120.9(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . : 26 December 2026 18:05:57
   Lease Expires . . . . . . . . . . : 26 December 2026 22:36:59
   Default Gateway . . . . . . . . . : fe80::a417:3dff:fe0e:ef4f%9
                                       10.48.120.39
   DHCP Server . . . . . . . . . . . : 10.48.120.39
   DHCPv6 IAID . . . . . . . . . . . : 85243341
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-30-7E-F9-AC-38-A7-46-41-0F-98
   DNS Servers . . . . . . . . . . . : 10.48.120.39
                                       2401:4900:ccef:a50a::e0
   NetBIOS over Tcpip. . . . . . . . : Enabled

Ethernet adapter Ethernet:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . : internal
   Description . . . . . . . . . . . : Realtek PCIe GbE Family Controller
   Physical Address. . . . . . . . . : 38-A7-46-41-0F-98
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Ethernet adapter vEthernet (WSL (Hyper-V firewall)):

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Hyper-V Virtual Ethernet Adapter
   Physical Address. . . . . . . . . : 00-15-5D-F1-35-5E
   DHCP Enabled. . . . . . . . . . . : No
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::4d13:8248:9694:7618%55(Preferred)
   IPv4 Address. . . . . . . . . . . : 172.22.240.1(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Default Gateway . . . . . . . . . :
   DHCPv6 IAID . . . . . . . . . . . : 922752349
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-30-7E-F9-AC-38-A7-46-41-0F-98
   NetBIOS over Tcpip. . . . . . . . : Enabled

C:\Users\Vasanthan Y>nslookup google.com
Server:  UnKnown
Address:  10.48.120.39

Non-authoritative answer:
Name:    google.com
Addresses:  2404:6800:4007:83a::200e
          142.251.223.238

## LDAP

LDAP allows applications to query directory information.

Example Base DN:
DC=abc,DC=local

Example User DN:
CN=employee01,OU=HR,DC=abc,DC=local

## Kerberos

Kerberos uses tickets for authentication.

Main components:
- Client
- Key Distribution Center
- Ticket Granting Ticket
- Service ticket

Practical command:
klist

C:\Users\Vasanthan Y>klist

Current LogonId is 0:0x66b41b5

Cached Tickets: (0)

## NTLM

NTLM uses challenge-response authentication and can be
used in compatibility and fallback scenarios.

## Relevance to our project

- DNS helps locate directory services.
- LDAP helps collect directory information.
- Kerberos and NTLM help us understand identity authentication.
- Our Python platform will process directory data and analyze
  identity relationships.

## Day 3 Learning Outcome

Understood the purpose of the four major Active Directory
communication and authentication technologies.