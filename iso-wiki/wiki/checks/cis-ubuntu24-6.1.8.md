---
type: Check
title: 6.1.8 Ensure permissions on /etc/gshadow- are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38677.
ids:
  cis: 6.1.8
  wazuh_check: 38677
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
content_sha256: fdfb10c2ed34069094c7020adbf1f54ec13b3b4e2e6eace2cb257f3916a11ba4
---

# Description

The /etc/gshadow- file is used to store backup information about groups that is critical to the security of those accounts, such as the hashed password and other security information.[^cis-policy]

# Rationale

It is critical to ensure that the /etc/gshadow- file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.[^cis-policy]

# Remediation

```text
Run one of the following commands to set ownership of /etc/gshadow- to root and group to either root or shadow: # chown root:root /etc/gshadow- # chown root:shadow /etc/gshadowRun the following command to remove excess permissions form /etc/gshadow-: # chmod u-x,g-wx,o-rwx /etc/gshadow-
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1003, T1003.008, T1222, T1222.002
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38677.
