---
type: Safeguard
title: 8.4 Standardize Time Synchronization
description: CIS Controls v8 safeguard 8.4 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '8.4'
  cis_control: '8'
  implementation_group: IG2
  iso27001:
  - A.8.17
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 5caeaa80a333cb73b584aa1003f7386c38061276bc7a681e1dbd06e22bdcb324
---

# Description

Standardize time synchronization. Configure at least two synchronized time sources across enterprise assets, where supported.[^cis-mapping]

# Classification

- CIS Control 8: Audit Log Management
- Implementation Group: IG2
- Asset type: Network
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.8.17](../iso27001/a-8.17.md) | Clock synchronization | Equivalent | official |

# Checks mapped to this safeguard

- [2.1.2.2 Ensure chrony is running as user _chrony.](../checks/cis-ubuntu24-2.1.2.2.md)
- [2.1.2.3 Ensure chrony is enabled and running.](../checks/cis-ubuntu24-2.1.2.3.md)
- [2.1.3.2 Ensure systemd-timesyncd is enabled and running.](../checks/cis-ubuntu24-2.1.3.2.md)
- [2.1.4.1 Ensure ntp access control is configured.](../checks/cis-ubuntu24-2.1.4.1.md)
- [2.1.4.3 Ensure ntp is running as user ntp.](../checks/cis-ubuntu24-2.1.4.3.md)
- [2.1.4.4 Ensure ntp is enabled and running.](../checks/cis-ubuntu24-2.1.4.4.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 8.4.
