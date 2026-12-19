---
type: Check
title: 6.1.3 Ensure permissions on /etc/group are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38672.
ids:
  cis: 6.1.3
  wazuh_check: 38672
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
content_sha256: 5061cef07d2af9f3f7c117b97b43680e5790bdb6c7f2d1b7ab20881dcd845217
---

# Description

The /etc/group file contains a list of all the valid groups defined in the system. The command below allows read/write access for root and read access for everyone else.[^cis-policy]

# Rationale

The /etc/group file needs to be protected from unauthorized changes by non-privileged users, but needs to be readable as this information is used with many non-privileged programs.[^cis-policy]

# Remediation

```text
Run the following command to set permissions on /etc/group : # chown root:root /etc/group # chmod u-x,go-wx /etc/group
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1003, T1003.008, T1222, T1222.002
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38672.
