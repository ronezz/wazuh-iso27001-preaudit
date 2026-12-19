---
type: Safeguard
title: 5.4 Restrict Administrator Privileges to Dedicated Administrator Accounts
description: CIS Controls v8 safeguard 5.4 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '5.4'
  cis_control: '5'
  implementation_group: IG1
  iso27001:
  - A.5.15
  - A.8.2
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 5cd170157826463f52c47da47602165a4eba17ff3da44f8e02f15894bb777eba
---

# Description

Restrict administrator privileges to dedicated administrator accounts on enterprise assets. Conduct general computing activities, such as internet browsing, email, and productivity suite use, from the user’s primary, non-privileged account.[^cis-mapping]

# Classification

- CIS Control 5: Account Management
- Implementation Group: IG1
- Asset type: Users
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.5.15](../iso27001/a-5.15.md) | Access control | Subset | official |
| [A.8.2](../iso27001/a-8.2.md) | Privileged access rights | Subset | official |

# Checks mapped to this safeguard

- [5.2.7 Ensure SSH root login is disabled.](../checks/cis-ubuntu24-5.2.7.md)
- [5.3.1 Ensure sudo is installed.](../checks/cis-ubuntu24-5.3.1.md)
- [5.3.2 Ensure sudo commands use pty.](../checks/cis-ubuntu24-5.3.2.md)
- [5.3.4 Ensure users must provide password for privilege escalation.](../checks/cis-ubuntu24-5.3.4.md)
- [5.3.5 Ensure re-authentication for privilege escalation is not disabled globally.](../checks/cis-ubuntu24-5.3.5.md)
- [5.3.6 Ensure sudo authentication timeout is configured correctly.](../checks/cis-ubuntu24-5.3.6.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 5.4.
