---
type: Safeguard
title: 8.9 Centralize Audit Logs
description: CIS Controls v8 safeguard 8.9 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '8.9'
  cis_control: '8'
  implementation_group: IG2
  iso27001: []
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 7aa32038f3b408778e04b8b66de2f6ccb9c0ac7db17311137e8ad1c43f977231
---

# Description

Centralize, to the extent possible, audit log collection and retention across enterprise assets.[^cis-mapping]

# Classification

- CIS Control 8: Audit Log Management
- Implementation Group: IG2
- Asset type: Network
- Security function: Detect

# ISO/IEC 27001:2022 mapping

The official mapping does not assign any ISO control to this safeguard.

# Checks mapped to this safeguard

- [4.2.1.5 Ensure journald is not configured to send logs to rsyslog.](../checks/cis-ubuntu24-4.2.1.5.md)
- [4.2.2.3 Ensure journald is configured to send logs to rsyslog.](../checks/cis-ubuntu24-4.2.2.3.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 8.9.
