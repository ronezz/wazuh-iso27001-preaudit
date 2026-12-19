---
type: Check
title: 1.1.2.2 Ensure nodev option set on /tmp partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38501.
ids:
  cis: 1.1.2.2
  wazuh_check: 38501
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
content_sha256: eed9b70f7868b16acfa529fe9d9e4741acacb03c3e7c8a86173fad0d8f43ac7d
---

# Description

The nodev mount option specifies that the filesystem cannot contain special devices.[^cis-policy]

# Rationale

Since the /tmp filesystem is not intended to support devices, set this option to ensure that users cannot create a block or character special devices in /tmp.[^cis-policy]

# Remediation

```text
Edit the /etc/fstab file and add nodev to the fourth field (mounting options) for the /tmp partition. Example: <device> /tmp <fstype> defaults,rw,nosuid,nodev,noexec,relatime 0 0 Run the following command to remount /tmp with the configured options: # mount -o remount /tmp.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1200
- MITRE ATT&CK mitigations: M1022

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38501.
