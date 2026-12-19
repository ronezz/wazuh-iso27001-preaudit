---
type: Check
title: 1.1.5.4 Ensure nosuid option set on /var/log partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38514.
ids:
  cis: 1.1.5.4
  wazuh_check: 38514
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
content_sha256: 9cd6b6d449fbe1fba229872bd82a29fc2fb80b8efdf566e5b2acdae61c8e86ec
---

# Description

The nosuid mount option specifies that the filesystem cannot contain setuid files.[^cis-policy]

# Rationale

Since the /var/log filesystem is only intended for log files, set this option to ensure that users cannot create setuid files in /var/log.[^cis-policy]

# Remediation

```text
IF the /var/log partition exists, edit the /etc/fstab file and add nosuid to the fourth field (mounting options) for the /var/log partition. Example: <device> /var/log <fstype> defaults,rw,nosuid,nodev,noexec,relatime 0 0 Run the following command to remount /var/log with the configured options: # mount -o remount /var/log.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1548, T1548.001
- MITRE ATT&CK mitigations: M1022

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38514.
