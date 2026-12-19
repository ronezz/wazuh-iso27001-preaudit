---
type: Check
title: 6.1.2 Ensure permissions on /etc/passwd- are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38671.
ids:
  cis: 6.1.2
  wazuh_check: 38671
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
content_sha256: 5f593c51d629886511ab4cbad216b5b696c0ffb20cc1e08a8b8428979f66af9c
---

# Description

The /etc/passwd- file contains backup user account information.[^cis-policy]

# Rationale

It is critical to ensure that the /etc/passwd- file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.[^cis-policy]

# Remediation

```text
Run the following command to set permissions on /etc/passwd- : # chown root:root /etc/passwd- # chmod u-x,go-wx /etc/passwd-
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1003, T1003.008, T1222, T1222.002
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38671.
