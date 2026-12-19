---
type: Safeguard
title: 4.5 Implement and Manage a Firewall on End-User Devices
description: CIS Controls v8 safeguard 4.5 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '4.5'
  cis_control: '4'
  implementation_group: IG1
  iso27001:
  - A.6.7
  - A.8.1
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 1208a19ac0345bc7844f4bcc7069a182060f9f06c65021583e8442d3fc993294
---

# Description

Implement and manage a host-based firewall or port-filtering tool on end-user devices, with a default-deny rule that drops all traffic except those services and ports that are explicitly allowed.[^cis-mapping]

# Classification

- CIS Control 4: Secure Configuration of Enterprise Assets and Software
- Implementation Group: IG1
- Asset type: Devices
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.6.7](../iso27001/a-6.7.md) | Remote working | Subset | official |
| [A.8.1](../iso27001/a-8.1.md) | User endpoint devices | Subset | official |

# Checks mapped to this safeguard

- [3.5.1.1 Ensure ufw is installed.](../checks/cis-ubuntu24-3.5.1.1.md)
- [3.5.1.2 Ensure iptables-persistent is not installed with ufw.](../checks/cis-ubuntu24-3.5.1.2.md)
- [3.5.1.3 Ensure ufw service is enabled.](../checks/cis-ubuntu24-3.5.1.3.md)
- [3.5.1.4 Ensure ufw loopback traffic is configured.](../checks/cis-ubuntu24-3.5.1.4.md)
- [3.5.1.7 Ensure ufw default deny firewall policy.](../checks/cis-ubuntu24-3.5.1.7.md)
- [3.5.2.1 Ensure nftables is installed.](../checks/cis-ubuntu24-3.5.2.1.md)
- [3.5.2.4 Ensure a nftables table exists.](../checks/cis-ubuntu24-3.5.2.4.md)
- [3.5.2.5 Ensure nftables base chains exist.](../checks/cis-ubuntu24-3.5.2.5.md)
- [3.5.2.8 Ensure nftables default deny firewall policy.](../checks/cis-ubuntu24-3.5.2.8.md)
- [3.5.2.9 Ensure nftables service is enabled.](../checks/cis-ubuntu24-3.5.2.9.md)
- [3.5.3.1.1 Ensure iptables packages are installed.](../checks/cis-ubuntu24-3.5.3.1.1.md)
- [3.5.3.1.2 Ensure nftables is not installed with iptables.](../checks/cis-ubuntu24-3.5.3.1.2.md)
- [3.5.3.1.3 Ensure ufw is uninstalled or disabled with iptables.](../checks/cis-ubuntu24-3.5.3.1.3.md)
- [3.5.3.2.1 Ensure iptables default deny firewall policy.](../checks/cis-ubuntu24-3.5.3.2.1.md)
- [3.5.3.2.2 Ensure iptables loopback traffic is configured.](../checks/cis-ubuntu24-3.5.3.2.2.md)
- [3.5.3.3.1 Ensure ip6tables default deny firewall policy.](../checks/cis-ubuntu24-3.5.3.3.1.md)
- [3.5.3.3.2 Ensure ip6tables loopback traffic is configured.](../checks/cis-ubuntu24-3.5.3.3.2.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 4.5.
