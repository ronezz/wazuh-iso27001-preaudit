---
type: Check
title: 2.2.12 Ensure HTTP Proxy Server is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38562.
ids:
  cis: 2.2.12
  wazuh_check: 38562
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1203
  - T1210
  - T1543
  - T1543.002
  mitre_tactics:
  - TA0008
  mitre_mitigations:
  - M1042
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 93a666c6c52cb11bf76732416db56d4b4fd2df9981c878223df98c3df56206a6
---

# Description

Squid is a standard proxy server used in many distributions and environments.[^cis-policy]

# Rationale

If there is no need for a proxy server, it is recommended that the squid proxy be deleted to reduce the potential attack surface.[^cis-policy]

# Remediation

```text
Run the following command to remove squid: # apt purge squid Additional Information: Several HTTP proxy servers exist. These and other services should be checked.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38562.
