---
type: Check
title: 1.7.6 Ensure permissions on /etc/issue.net are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38542.
ids:
  cis: 1.7.6
  wazuh_check: 38542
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
content_sha256: e21f549fddb07fcf8347e017e4a2f66ceb63e9649e3a9ce202910953a131bd7b
---

# Description

The contents of the /etc/issue.net file are displayed to users prior to login for remote connections from configured services.[^cis-policy]

# Rationale

If the /etc/issue.net file does not have the correct ownership it could be modified by unauthorized users with incorrect or misleading information.[^cis-policy]

# Remediation

```text
Run the following commands to set permissions on /etc/issue.net : # chown root:root $(readlink -e /etc/issue.net) # chmod u-x,go-wx $(readlink -e /etc/issue.net)
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1222, T1222.002
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38542.
