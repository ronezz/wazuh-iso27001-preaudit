---
type: Safeguard
title: 4.1 Establish and Maintain a Secure Configuration Process
description: CIS Controls v8 safeguard 4.1 and its ISO/IEC 27001:2022 mapping.
ids:
  cis_csc_v8: '4.1'
  cis_control: '4'
  implementation_group: IG1
  iso27001:
  - A.8.1
  - A.8.9
sources:
- id: cis-mapping
  resource: ../../sources/cis-mapping/cis-controls-v8-iso27001-2022.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 6007038275cb980bb3eea9ecc022c33b4e61abccbb89bfedb1bbb23d397f2495
---

# Description

Establish and maintain a secure configuration process for enterprise assets (end-user devices, including portable and mobile, non-computing/IoT devices, and servers) and software (operating systems and applications). Review and update documentation annually, or when significant enterprise changes occur that could impact this Safeguard.[^cis-mapping]

# Classification

- CIS Control 4: Secure Configuration of Enterprise Assets and Software
- Implementation Group: IG1
- Asset type: Applications
- Security function: Protect

# ISO/IEC 27001:2022 mapping

| Control | Title | Relationship | Origin |
|---|---|---|---|
| [A.8.1](../iso27001/a-8.1.md) | User endpoint devices | Subset | official |
| [A.8.9](../iso27001/a-8.9.md) | Configuration management | Subset | official |

# Checks mapped to this safeguard

- [4.1.4.11 Ensure cryptographic mechanisms are used to protect the integrity of audit tools.](../checks/cis-ubuntu24-4.1.4.11.md)
- [5.2.6 Ensure SSH PAM is enabled.](../checks/cis-ubuntu24-5.2.6.md)
- [5.2.8 Ensure SSH HostbasedAuthentication is disabled.](../checks/cis-ubuntu24-5.2.8.md)
- [5.2.9 Ensure SSH PermitEmptyPasswords is disabled.](../checks/cis-ubuntu24-5.2.9.md)
- [5.2.10 Ensure SSH PermitUserEnvironment is disabled.](../checks/cis-ubuntu24-5.2.10.md)
- [5.2.11 Ensure SSH IgnoreRhosts is enabled.](../checks/cis-ubuntu24-5.2.11.md)
- [5.2.16 Ensure SSH AllowTcpForwarding is disabled.](../checks/cis-ubuntu24-5.2.16.md)
- [5.2.17 Ensure SSH warning banner is configured.](../checks/cis-ubuntu24-5.2.17.md)
- [5.2.19 Ensure SSH MaxStartups is configured.](../checks/cis-ubuntu24-5.2.19.md)
- [5.2.21 Ensure SSH LoginGraceTime is set to one minute or less.](../checks/cis-ubuntu24-5.2.21.md)

[^cis-mapping]: Official CIS Controls v8 to ISO/IEC 27001:2022 mapping, safeguard 4.1.
