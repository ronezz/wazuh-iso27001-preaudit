---
type: Safeguard
title: 3.11 Encrypt Sensitive Data at Rest
description: CIS Controls v8 safeguard 3.11 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '3.11'
  cis_control: '3'
  implementation_group: IG2
  iso27001:
  - A.5.33
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 08a0bad2b3fec374649515680de7266b691122e36665c222d5c1540bff1ba905
---

# Description

Encrypt sensitive data at rest on servers, applications, and databases containing sensitive data. Storage-layer encryption, also known as server-side encryption, meets the minimum requirement of this Safeguard. Additional encryption methods may include application-layer encryption, also known as client-side encryption, where access to the data storage device(s) does not permit access to the plain-text data.[^cis-mapping]

# Classification

- CIS Control 3: Data Protection
- Implementation Group: IG2
- Asset type: Data
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.5.33](../iso27001/a-5.33.md) | Protection of records | Subset | official |

# Checks mapped to this safeguard

- [5.4.4 Ensure password hashing algorithm is up to date with the latest standards.](../checks/cis-ubuntu24-5.4.4.md)
- [6.2.1 Ensure accounts in /etc/passwd use shadowed passwords.](../checks/cis-ubuntu24-6.2.1.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 3.11.
