---
type: Check
title: 5.5.1.4 Ensure inactive password lock is 30 days or less.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38668.
ids:
  cis: 5.5.1.4
  wazuh_check: 38668
  cis_csc_v8:
  - '5.2'
  cis_csc_v7:
  - '4.4'
  mitre_techniques:
  - T1078
  - T1078.002
  - T1078.003
  mitre_tactics:
  - TA0001
  mitre_mitigations:
  - M1027
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 940280859c1af56c9207aa600db038fd65ad3d0c29a755a2d52ef1bb5342f395
---

# Description

User accounts that have been inactive for over a given period of time can be automatically disabled. It is recommended that accounts that are inactive for 30 days after password expiration be disabled.[^cis-policy]

# Rationale

Inactive accounts pose a threat to system security since the users are not logging in to notice failed login attempts or other anomalies.[^cis-policy]

# Remediation

```text
Run the following command to set the default password inactivity period to 30 days: # useradd -D -f 30 Modify user parameters for all users with a password set to match: # chage --inactive 30 <user>
```

# Mappings

- CIS Controls v8: [5.2](../safeguards/csc-v8-5.2.md)
- MITRE ATT&CK techniques: T1078, T1078.002, T1078.003
- MITRE ATT&CK mitigations: M1027

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38668.
