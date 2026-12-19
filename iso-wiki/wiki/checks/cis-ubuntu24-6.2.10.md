---
type: Check
title: 6.2.10 Ensure root is the only UID 0 account.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38681.
ids:
  cis: 6.2.10
  wazuh_check: 38681
  mitre_techniques:
  - T1548
  mitre_tactics:
  - TA0001
  mitre_mitigations:
  - M1026
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 9cea48ed25f8f50836c4b91a9c600db4802c2538776ef8d5de8c70c387356f77
---

# Description

Any account with UID 0 has superuser privileges on the system.[^cis-policy]

# Rationale

This access must be limited to only the default root account and only from the system console. Administrative access must be through an unprivileged account using an approved mechanism as noted in Item 5.6 Ensure access to the su command is restricted.[^cis-policy]

# Remediation

```text
Remove any users other than root with UID 0 or assign them a new UID if appropriate.
```

# Mappings

- MITRE ATT&CK techniques: T1548
- MITRE ATT&CK mitigations: M1026

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38681.
