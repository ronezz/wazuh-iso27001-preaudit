---
type: Check
title: 1.7.4 Ensure permissions on /etc/motd are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38540.
ids:
  cis: 1.7.4
  wazuh_check: 38540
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
content_sha256: fb7f78e064692199f2be5f191a58cb248a0ccd30082c02a6a86836239d31c336
---

# Description

The contents of the /etc/motd file are displayed to users after login and function as a message of the day for authenticated users.[^cis-policy]

# Rationale

If the /etc/motd file does not have the correct ownership it could be modified by unauthorized users with incorrect or misleading information.[^cis-policy]

# Remediation

```text
Run the following commands to set permissions on /etc/motd : # chown root:root $(readlink -e /etc/motd) # chmod u-x,go-wx $(readlink -e /etc/motd) OR run the following command to remove the /etc/motd file: # rm /etc/motd
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1222, T1222.002
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38540.
