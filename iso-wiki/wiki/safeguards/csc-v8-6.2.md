---
type: Safeguard
title: 6.2 Establish an Access Revoking Process
description: CIS Controls v8 safeguard 6.2 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '6.2'
  cis_control: '6'
  implementation_group: IG1
  iso27001:
  - A.5.16
  - A.5.18
  - A.6.5
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 1813be69e27746ca94070ec063c8ec6ff7433b08cfab93e9c3cea7c8f6674ff2
---

# Description

Establish and follow a process, preferably automated, for revoking access to enterprise assets, through disabling accounts immediately upon termination, rights revocation, or role change of a user. Disabling accounts, instead of deleting accounts, may be necessary to preserve audit trails.[^cis-mapping]

# Classification

- CIS Control 6: Access Control Management
- Implementation Group: IG1
- Asset type: Users
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.5.16](../iso27001/a-5.16.md) | Identity management | Subset | official |
| [A.5.18](../iso27001/a-5.18.md) | Access rights | Subset | official |
| [A.6.5](../iso27001/a-6.5.md) | Responsibilities after termination or change of employment | Subset | official |

# Checks mapped to this safeguard

- [5.4.2 Ensure lockout for failed password attempts is configured.](../checks/cis-ubuntu24-5.4.2.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 6.2.
