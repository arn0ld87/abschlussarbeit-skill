# Netzplan und Netzwerkdokumentation

Adressen in Dokumentationen anonymisieren: private Netze (RFC 1918) beibehalten ist meist unkritisch; öffentliche Adressen durch Dokumentationsnetze ersetzen (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24, IPv6 2001:db8::/32).

## Logischer Netzplan

```mermaid

flowchart LR
    inet(("Internet"))
    fw["Firewall<br/>Modell: noch offen"]
    sw["Core-Switch"]

    inet --- fw
    fw --- sw

    sw ---|"VLAN 10"| cl["Clientnetz"]
    sw ---|"VLAN 20"| srv["Servernetz"]
    sw ---|"VLAN 99"| mgmt["Managementnetz"]

    classDef internet fill:#e2e8f0,stroke:#64748b,color:#0f172a
    classDef firewall fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef switch fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef network fill:#f0fdf4,stroke:#16a34a,color:#14532d

    class inet internet
    class fw firewall
    class sw switch
    class cl,srv,mgmt network
```

Abb. N: Logischer Netzplan (Soll) – [[OFFEN: anpassen]]

## IP-Adressplan

Tabelle N: IP-Adressplan

| VLAN-ID | Name | Netz/Präfix | Gateway | DHCP-Bereich | Zweck |
| ------- | ---- | ------------ | ------- | ------------ | ----- |
|         |      |              |         |              |       |

Prüfen: `python3 -c "import ipaddress as i; n=i.ip_network('NETZ'); print(n.netmask, n.num_addresses-2, n.broadcast_address)"`

## Geräteliste

| Hostname | Gerät/Modell | Firmware/OS | IP (Mgmt) | Standort | Port/Uplink |
| -------- | ------------- | ----------- | --------- | -------- | ----------- |

## Firewall-/ACL-Regeln (Auszug)

| Nr | Quelle | Ziel | Dienst/Port | Aktion     | Begründung  |
| -- | ------ | ---- | ----------- | ---------- | ------------ |
| 1  |        |      |             | erlauben   |              |
| n  | any    | any  | any         | verweigern | Default deny |

## Physischer Plan

[[OFFEN: Rack-/Raumplan, Verkabelung, Patchfeld – als Abbildung]]
