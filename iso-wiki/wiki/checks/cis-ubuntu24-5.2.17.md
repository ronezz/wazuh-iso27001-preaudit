---
type: Check
title: 5.2.17 Ensure SSH warning banner is configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38648.
ids:
  cis: 5.2.17
  wazuh_check: 38648
  cis_csc_v8:
  - '4.1'
  cis_csc_v7:
  - '5.1'
  mitre_tactics:
  - TA0001
  - TA0007
  mitre_mitigations:
  - M1035
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 8d1cc13bacac9326167cf7d8851f9210fa5dc80d7029394f0e59d431eab64fbc
---

# Description

The Banner parameter specifies a file whose contents must be sent to the remote user before authentication is permitted. By default, no banner is displayed.[^cis-policy]

# Rationale

Banners are used to warn connecting users of the particular site's policy regarding connection. Presenting a warning message prior to the normal user login may assist the prosecution of trespassers on the computer system.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: Banner /etc/issue.net
```

# Mappings

- CIS Controls v8: [4.1](../safeguards/csc-v8-4.1.md)
- MITRE ATT&CK mitigations: M1035

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38648.
