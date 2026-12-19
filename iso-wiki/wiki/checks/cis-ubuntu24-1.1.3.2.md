---
type: Check
title: 1.1.3.2 Ensure nodev option set on /var partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38505.
ids:
  cis: 1.1.3.2
  wazuh_check: 38505
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1200
  mitre_tactics:
  - TA0005
  mitre_mitigations:
  - M1038
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: c20c78f3c016398c4561bc3d9f1bbd350abadced6c1adf8d27ae191e4143db65
---

# Description

The nodev mount option specifies that the filesystem cannot contain special devices.[^cis-policy]

# Rationale

Since the /var filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in /var.[^cis-policy]

# Remediation

```text
IF the /var partition exists, edit the /etc/fstab file and add nodev to the fourth field (mounting options) for the /var partition. Example: <device> /var <fstype> defaults,rw,nosuid,nodev,relatime 0 0 Run the following command to remount /var with the configured options: # mount -o remount /var.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1200
- MITRE ATT&CK mitigations: M1038

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38505.
