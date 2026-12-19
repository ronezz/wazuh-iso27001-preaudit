---
type: Safeguard
title: 5.2 Use Unique Passwords
description: CIS Controls v8 safeguard 5.2 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '5.2'
  cis_control: '5'
  implementation_group: IG1
  iso27001:
  - A.5.17
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: ccb7d9449129777d348facecac7e4d4438e0976b80c48c2fdc3e03b8716d72f3
---

# Description

Use unique passwords for all enterprise assets. Best practice implementation includes, at a minimum, an 8-character password for accounts using MFA and a 14-character password for accounts not using MFA.[^cis-mapping]

# Classification

- CIS Control 5: Account Management
- Implementation Group: IG1
- Asset type: Users
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.5.17](../iso27001/a-5.17.md) | Authentication information | Subset | official |

# Checks mapped to this safeguard

- [1.4.1 Ensure bootloader password is set.](../checks/cis-ubuntu24-1.4.1.md)
- [1.4.3 Ensure authentication required for single user mode.](../checks/cis-ubuntu24-1.4.3.md)
- [5.4.1 Ensure password creation requirements are configured.](../checks/cis-ubuntu24-5.4.1.md)
- [5.4.3 Ensure password reuse is limited.](../checks/cis-ubuntu24-5.4.3.md)
- [5.5.1.1 Ensure minimum days between password changes is configured.](../checks/cis-ubuntu24-5.5.1.1.md)
- [5.5.1.2 Ensure password expiration is 365 days or less.](../checks/cis-ubuntu24-5.5.1.2.md)
- [5.5.1.3 Ensure password expiration warning days is 7 or more.](../checks/cis-ubuntu24-5.5.1.3.md)
- [5.5.1.4 Ensure inactive password lock is 30 days or less.](../checks/cis-ubuntu24-5.5.1.4.md)
- [6.2.2 Ensure /etc/shadow password fields are not empty.](../checks/cis-ubuntu24-6.2.2.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 5.2.
