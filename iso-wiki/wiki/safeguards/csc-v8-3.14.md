---
type: Safeguard
title: 3.14 Log Sensitive Data Access
description: CIS Controls v8 safeguard 3.14 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '3.14'
  cis_control: '3'
  implementation_group: IG3
  iso27001:
  - A.8.15
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: b041185e6a325bad147aac730a2d5b702e29863835df5fb7619169eb48f462c7
---

# Description

Log sensitive data access, including modification and disposal.[^cis-mapping]

# Classification

- CIS Control 3: Data Protection
- Implementation Group: IG3
- Asset type: Data
- Security function: Detect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.8.15](../iso27001/a-8.15.md) | Logging | Subset | official |

# Checks mapped to this safeguard

- [1.3.1 Ensure AIDE is installed.](../checks/cis-ubuntu24-1.3.1.md)
- [1.5.2 Ensure prelink is not installed.](../checks/cis-ubuntu24-1.5.2.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 3.14.
