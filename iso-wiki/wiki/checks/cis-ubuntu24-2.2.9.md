---
type: Check
title: 2.2.9 Ensure HTTP server is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38559.
ids:
  cis: 2.2.9
  wazuh_check: 38559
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
content_sha256: 330e6d80ea7dc0f9e79fffe59dcf72667d6b2895c7d2d4a3c44e11a9afaea41b
---

# Description

HTTP or web servers provide the ability to host web site content.[^cis-policy]

# Rationale

Unless there is a need to run the system as a web server, it is recommended that the package be deleted to reduce the potential attack surface.[^cis-policy]

# Remediation

```text
Run the following command to remove apache: # apt purge apache2 Additional Information: Several httpd servers exist and can use other service names. apache2 and nginx are example services that provide an HTTP server. These and other services should also be audited
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38559.
