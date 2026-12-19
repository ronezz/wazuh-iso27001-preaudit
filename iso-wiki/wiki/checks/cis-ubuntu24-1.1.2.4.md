---
type: Check
title: 1.1.2.4 Ensure nosuid option set on /tmp partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38503.
ids:
  cis: 1.1.2.4
  wazuh_check: 38503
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
  - M1022
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: f8426a42155302d859735c1b71c0da1cefbd1f51e2f791ec061ec8e4cc456702
---

# Description

The nosuid mount option specifies that the filesystem cannot contain setuid files.[^cis-policy]

# Rationale

Since the /tmp filesystem is only intended for temporary file storage, set this option to ensure that users cannot create setuid files in /tmp.[^cis-policy]

# Remediation

```text
Edit the /etc/fstab file and add nosuid to the fourth field (mounting options) for the /tmp partition. Example: <device> /tmp <fstype> defaults,rw,nosuid,nodev,noexec,relatime 0 0 Run the following command to remount /tmp with the configured options: # mount -o remount /tmp.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1548, T1548.001
- MITRE ATT&CK mitigations: M1022

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38503.
