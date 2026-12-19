---
type: Check
title: 6.1.4 Ensure permissions on /etc/group- are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38673.
ids:
  cis: 6.1.4
  wazuh_check: 38673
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
content_sha256: f1ddc573e93023c6e5e670bf33c393bfae07fc1e98e5e37524beec492a5a8f10
---

# Description

The /etc/group- file contains a backup list of all the valid groups defined in the system.[^cis-policy]

# Rationale

It is critical to ensure that the /etc/group- file is protected from unauthorized access. Although it is protected by default, the file permissions could be changed either inadvertently or through malicious actions.[^cis-policy]

# Remediation

```text
Run the following command to set permissions on /etc/group- : # chown root:root /etc/group- # chmod u-x,go-wx /etc/group-
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1003, T1003.008, T1222, T1222.002
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38673.
