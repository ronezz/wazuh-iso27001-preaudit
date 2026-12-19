---
type: Check
title: 6.2.2 Ensure /etc/shadow password fields are not empty.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38679.
ids:
  cis: 6.2.2
  wazuh_check: 38679
  cis_csc_v8:
  - '5.2'
  cis_csc_v7:
  - '4.4'
  mitre_techniques:
  - T1078
  - T1078.001
  - T1078.003
  mitre_tactics:
  - TA0003
  mitre_mitigations:
  - M1027
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: a46c327e99a775b692c22b7576f7a78e20ff9d4f9b7472ef63b0c417f6de6ba3
---

# Description

An account with an empty password field means that anybody may log in as that user without providing a password.[^cis-policy]

# Rationale

All accounts must have passwords or be locked to prevent the account from being used by an unauthorized user.[^cis-policy]

# Remediation

```text
If any accounts in the /etc/shadow file do not have a password, run the following command to lock the account until it can be determined why it does not have a password: # passwd -l <username> Also, check to see if the account is logged in and investigate what it is being used for to determine if it needs to be forced off.
```

# Mappings

- CIS Controls v8: [5.2](../safeguards/csc-v8-5.2.md)
- MITRE ATT&CK techniques: T1078, T1078.001, T1078.003
- MITRE ATT&CK mitigations: M1027

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38679.
