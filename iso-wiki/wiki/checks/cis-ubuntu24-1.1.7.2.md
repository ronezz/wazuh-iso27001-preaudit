---
type: Check
title: 1.1.7.2 Ensure nodev option set on /home partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38520.
ids:
  cis: 1.1.7.2
  wazuh_check: 38520
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1200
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
content_sha256: 1e3a884f3a588b9b5bbffb48cc1898633b2193087add5b1a1c53ade6ce2abb64
---

# Description

The nodev mount option specifies that the filesystem cannot contain special devices.[^cis-policy]

# Rationale

Since the /home filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in /var.[^cis-policy]

# Remediation

```text
IF the /home partition exists, edit the /etc/fstab file and add nodev to the fourth field (mounting options) for the /home partition. Example: <device> /home <fstype> defaults,rw,nosuid,nodev,relatime 0 0 Run the following command to remount /home with the configured options: # mount -o remount /home.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1200
- MITRE ATT&CK mitigations: M1022

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38520.
