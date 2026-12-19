---
type: Check
title: 5.2.1 Ensure permissions on /etc/ssh/sshd_config are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38634.
ids:
  cis: 5.2.1
  wazuh_check: 38634
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1098
  - T1098.004
  - T1543
  - T1543.002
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
content_sha256: b137de6944863e27bbe68313aa6fdffdbe54057acdfd4e2700bb1e5783348d67
---

# Description

The /etc/ssh/sshd_config file contains configuration specifications for sshd. The command below sets the owner and group of the file to root.[^cis-policy]

# Rationale

The /etc/ssh/sshd_config file needs to be protected from unauthorized changes by non-privileged users.[^cis-policy]

# Remediation

```text
Run the following commands to set ownership and permissions on /etc/ssh/sshd_config: # chown root:root /etc/ssh/sshd_config # chmod og-rwx /etc/ssh/sshd_config.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1098, T1098.004, T1543, T1543.002
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38634.
