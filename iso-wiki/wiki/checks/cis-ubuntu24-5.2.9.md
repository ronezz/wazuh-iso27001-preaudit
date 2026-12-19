---
type: Check
title: 5.2.9 Ensure SSH PermitEmptyPasswords is disabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38640.
ids:
  cis: 5.2.9
  wazuh_check: 38640
  cis_csc_v8:
  - '4.1'
  cis_csc_v7:
  - '16.3'
  mitre_techniques:
  - T1021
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
content_sha256: 08ec8e4c5abf7c951e74431166c13bc127cf1b6a2a2ad46aab8d10982eaa32c7
---

# Description

The PermitEmptyPasswords parameter specifies if the SSH server allows login to accounts with empty password strings.[^cis-policy]

# Rationale

Disallowing remote shell access to accounts that have an empty password reduces the probability of unauthorized access to the system.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: PermitEmptyPasswords no
```

# Mappings

- CIS Controls v8: [4.1](../safeguards/csc-v8-4.1.md)
- MITRE ATT&CK techniques: T1021
- MITRE ATT&CK mitigations: M1042

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38640.
