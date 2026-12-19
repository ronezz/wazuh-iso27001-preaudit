---
type: Check
title: 1.1.3.3 Ensure nosuid option set on /var partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38506.
ids:
  cis: 1.1.3.3
  wazuh_check: 38506
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1548
  - T1548.001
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
content_sha256: cfa2fb35cb398a0b31c688f5858b7ebb9d2125181d162e5209c8b890f4c6e8bf
---

# Description

The nosuid mount option specifies that the filesystem cannot contain setuid files.[^cis-policy]

# Rationale

Since the /var filesystem is only intended for variable files such as logs, set this option to ensure that users cannot create setuid files in /var.[^cis-policy]

# Remediation

```text
IF the /var partition exists, edit the /etc/fstab file and add nosuid to the fourth field (mounting options) for the /var partition. Example: <device> /var <fstype> defaults,rw,nosuid,nodev,relatime 0 0 Run the following command to remount /var with the configured options: # mount -o remount /var.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1548, T1548.001
- MITRE ATT&CK mitigations: M1038

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38506.
