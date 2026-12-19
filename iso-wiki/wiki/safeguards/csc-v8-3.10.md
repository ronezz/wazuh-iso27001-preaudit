---
type: Safeguard
title: 3.10 Encrypt Sensitive Data in Transit
description: CIS Controls v8 safeguard 3.10 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '3.10'
  cis_control: '3'
  implementation_group: IG2
  iso27001:
  - A.5.14
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 194dd75c730f146c260d737b09a9caaa23caa0cdd43f4e52e07103fbf56b98cc
---

# Description

Encrypt sensitive data in transit. Example implementations can include: Transport Layer Security (TLS) and Open Secure Shell (OpenSSH).[^cis-mapping]

# Classification

- CIS Control 3: Data Protection
- Implementation Group: IG2
- Asset type: Data
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.5.14](../iso27001/a-5.14.md) | Information transfer | Subset | official |

# Checks mapped to this safeguard

- [5.2.13 Ensure only strong Ciphers are used.](../checks/cis-ubuntu24-5.2.13.md)
- [5.2.14 Ensure only strong MAC algorithms are used.](../checks/cis-ubuntu24-5.2.14.md)
- [5.2.15 Ensure only strong Key Exchange algorithms are used.](../checks/cis-ubuntu24-5.2.15.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 3.10.
