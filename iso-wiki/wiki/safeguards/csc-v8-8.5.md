---
type: Safeguard
title: 8.5 Collect Detailed Audit Logs
description: CIS Controls v8 safeguard 8.5 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '8.5'
  cis_control: '8'
  implementation_group: IG2
  iso27001:
  - A.5.28
  - A.8.15
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: e9c53f024638f2c271a4251aba23a72504e288845055cb339b4d1d5d8cda6a94
---

# Description

Configure detailed audit logging for enterprise assets containing sensitive data. Include event source, date, username, timestamp, source addresses, destination addresses, and other useful elements that could assist in a forensic investigation.[^cis-mapping]

# Classification

- CIS Control 8: Audit Log Management
- Implementation Group: IG2
- Asset type: Network
- Security function: Detect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.5.28](../iso27001/a-5.28.md) | Collection of evidence | Subset | official |
| [A.8.15](../iso27001/a-8.15.md) | Logging | Subset | official |

# Checks mapped to this safeguard

- [4.1.1.1 Ensure auditd is installed.](../checks/cis-ubuntu24-4.1.1.1.md)
- [4.1.3.1 Ensure changes to system administration scope (sudoers) is collected.](../checks/cis-ubuntu24-4.1.3.1.md)
- [4.1.3.2 Ensure actions as another user are always logged.](../checks/cis-ubuntu24-4.1.3.2.md)
- [4.1.3.4 Ensure events that modify date and time information are collected.](../checks/cis-ubuntu24-4.1.3.4.md)
- [4.1.3.5 Ensure events that modify the system's network environment are collected.](../checks/cis-ubuntu24-4.1.3.5.md)
- [4.1.3.8 Ensure events that modify user/group information are collected.](../checks/cis-ubuntu24-4.1.3.8.md)
- [4.1.3.11 Ensure session initiation information is collected.](../checks/cis-ubuntu24-4.1.3.11.md)
- [4.1.3.12 Ensure login and logout events are collected.](../checks/cis-ubuntu24-4.1.3.12.md)
- [4.1.3.14 Ensure events that modify the system's Mandatory Access Controls are collected.](../checks/cis-ubuntu24-4.1.3.14.md)
- [4.1.3.20 Ensure the audit configuration is immutable.](../checks/cis-ubuntu24-4.1.3.20.md)
- [5.2.18 Ensure SSH MaxAuthTries is set to 4 or less.](../checks/cis-ubuntu24-5.2.18.md)
- [5.3.3 Ensure sudo log file exists.](../checks/cis-ubuntu24-5.3.3.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 8.5.
