---
type: Check
title: 1.1.6.4 Ensure nosuid option set on /var/log/audit partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38518.
ids:
  cis: 1.1.6.4
  wazuh_check: 38518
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
content_sha256: 18c6410292841060eaca1bbd338363b8c27ec220f8b323f79f09ae98412a5ee2
---

# Description

The nosuid mount option specifies that the filesystem cannot contain setuid files.[^cis-policy]

# Rationale

Since the /var/log/audit filesystem is only intended for variable files such as logs, set this option to ensure that users cannot create setuid files in /var/log/audit.[^cis-policy]

# Remediation

```text
IF the /var/log/audit partition exists, edit the /etc/fstab file and add nosuid to the fourth field (mounting options) for the /var/log/audit partition. Example: <device> /var/log/audit <fstype> defaults,rw,nosuid,nodev,noexec,relatime 0 0 Run the following command to remount /var/log/audit with the configured options: # mount -o remount /var/log/audit.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1548, T1548.001
- MITRE ATT&CK mitigations: M1022

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38518.
