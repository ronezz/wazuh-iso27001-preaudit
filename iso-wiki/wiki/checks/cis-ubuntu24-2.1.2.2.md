---
type: Check
title: 2.1.2.2 Ensure chrony is running as user _chrony.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38545.
ids:
  cis: 2.1.2.2
  wazuh_check: 38545
  cis_csc_v8:
  - '8.4'
  cis_csc_v7:
  - '6.1'
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 9e48ed9e196af523be08e769d29a2b362a22de74986926b4ecf6683a69c61b4d
---

# Description

The chrony package is installed with a dedicated user account _chrony. This account is granted the access required by the chronyd service.[^cis-policy]

# Rationale

The chronyd service should run with only the required privileges.[^cis-policy]

# Remediation

```text
Add or edit the user line to /etc/chrony/chrony.conf or a file ending in .conf in /etc/chrony/conf.d/: user _chrony OR If another time synchronization service is in use on the system, run the following command to remove chrony from the system: # apt purge chrony
```

# Mappings

- CIS Controls v8: [8.4](../safeguards/csc-v8-8.4.md)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38545.
