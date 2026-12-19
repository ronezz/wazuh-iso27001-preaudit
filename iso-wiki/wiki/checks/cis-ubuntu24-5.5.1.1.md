---
type: Check
title: 5.5.1.1 Ensure minimum days between password changes is configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38665.
ids:
  cis: 5.5.1.1
  wazuh_check: 38665
  cis_csc_v8:
  - '5.2'
  cis_csc_v7:
  - '4.4'
  mitre_techniques:
  - T1078
  - T1078.001
  - T1078.002
  - T1078.003
  - T1078.004
  - T1110
  - T1110.004
  mitre_tactics:
  - TA0006
  mitre_mitigations:
  - M1027
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 7187a738f43e471b950683c836d7d73dc4ddcba7d2831145723fa439ac3a1572
---

# Description

The PASS_MIN_DAYS parameter in /etc/login.defs allows an administrator to prevent users from changing their password until a minimum number of days have passed since the last time the user changed their password. It is recommended that PASS_MIN_DAYS parameter be set to 1 or more days.[^cis-policy]

# Rationale

By restricting the frequency of password changes, an administrator can prevent users from repeatedly changing their password in an attempt to circumvent password reuse controls.[^cis-policy]

# Remediation

```text
Set the PASS_MIN_DAYS parameter to 1 in /etc/login.defs : PASS_MIN_DAYS 1 Modify user parameters for all users with a password set to match: # chage --mindays 1 <user>
```

# Mappings

- CIS Controls v8: [5.2](../safeguards/csc-v8-5.2.md)
- MITRE ATT&CK techniques: T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.004
- MITRE ATT&CK mitigations: M1027

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38665.
