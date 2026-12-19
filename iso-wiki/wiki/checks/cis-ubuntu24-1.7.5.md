---
type: Check
title: 1.7.5 Ensure permissions on /etc/issue are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38541.
ids:
  cis: 1.7.5
  wazuh_check: 38541
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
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
content_sha256: dfecfdd8bb2eba917df78a9685ae7cdca3403daec17c44cb8b914d8164659041
---

# Description

The contents of the /etc/issue file are displayed to users prior to login for local terminals.[^cis-policy]

# Rationale

If the /etc/issue file does not have the correct ownership it could be modified by unauthorized users with incorrect or misleading information.[^cis-policy]

# Remediation

```text
Run the following commands to set permissions on /etc/issue : # chown root:root $(readlink -e /etc/issue) # chmod u-x,go-wx $(readlink -e /etc/issue) Default Value: Access: (0644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root).
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1222, T1222.002
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38541.
