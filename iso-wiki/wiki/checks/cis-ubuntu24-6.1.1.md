---
type: Check
title: 6.1.1 Ensure permissions on /etc/passwd are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38670.
ids:
  cis: 6.1.1
  wazuh_check: 38670
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1003
  - T1003.008
  - T1222
  - T1222.002
  mitre_tactics:
  - TA0005
  mitre_mitigations:
  - M1022
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 801ea8dcb215e8b9203f361237fd1d45245177bf01bc1be1452308aa2f6376ce
---

# Description

The /etc/passwd file contains user account information that is used by many system utilities and therefore must be readable for these utilities to operate.[^cis-policy]

# Rationale

It is critical to ensure that the /etc/passwd file is protected from unauthorized write access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.[^cis-policy]

# Remediation

```text
Run the following command to set permissions on /etc/passwd: # chown root:root /etc/passwd # chmod u-x,go-wx /etc/passwd
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1003, T1003.008, T1222, T1222.002
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38670.
