---
type: Safeguard
title: 8.3 Ensure Adequate Audit Log Storage
description: CIS Controls v8 safeguard 8.3 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '8.3'
  cis_control: '8'
  implementation_group: IG1
  iso27001:
  - A.8.6
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 5bfc829e1f90736bdede488ab074a5d146fa0ce5a09a81d6be7a628493219345
---

# Description

Ensure that logging destinations maintain adequate storage to comply with the enterprise’s audit log management process.[^cis-mapping]

# Classification

- CIS Control 8: Audit Log Management
- Implementation Group: IG1
- Asset type: Network
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.8.6](../iso27001/a-8.6.md) | Capacity management | Subset | official |

# Checks mapped to this safeguard

- [1.1.5.1 Ensure separate partition exists for /var/log.](../checks/cis-ubuntu24-1.1.5.1.md)
- [1.1.6.1 Ensure separate partition exists for /var/log/audit.](../checks/cis-ubuntu24-1.1.6.1.md)
- [4.1.2.2 Ensure audit log storage size is configured.](../checks/cis-ubuntu24-4.1.2.2-38594.md)
- [4.1.2.2 Ensure audit logs are not automatically deleted.](../checks/cis-ubuntu24-4.1.2.2-38595.md)
- [4.1.2.3 Ensure system is disabled when audit logs are full.](../checks/cis-ubuntu24-4.1.2.3.md)
- [4.2.1.3 Ensure journald is configured to compress large log files.](../checks/cis-ubuntu24-4.2.1.3.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 8.3.
