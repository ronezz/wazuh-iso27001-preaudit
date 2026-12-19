---
type: Check
title: 1.1.5.2 Ensure nodev option set on /var/log partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38512.
ids:
  cis: 1.1.5.2
  wazuh_check: 38512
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
content_sha256: 82601aaccb573d83d375be954737c2dec68259fc9f2a072b41938fcfaa9f1cd1
---

# Description

The nodev mount option specifies that the filesystem cannot contain special devices.[^cis-policy]

# Rationale

Since the /var/log filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in /var/log.[^cis-policy]

# Remediation

```text
IF the /var/log partition exists, edit the /etc/fstab file and add nodev to the fourth field (mounting options) for the /var/log partition. Example: <device> /var/log <fstype> defaults,rw,nosuid,nodev,noexec,relatime 0 0 Run the following command to remount /var/log with the configured options: # mount -o remount /var/log.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1200
- MITRE ATT&CK mitigations: M1022

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38512.
