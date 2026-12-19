---
type: Check
title: 1.1.6.2 Ensure noexec option set on /var/log/audit partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38516.
ids:
  cis: 1.1.6.2
  wazuh_check: 38516
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1204
  - T1204.002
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
content_sha256: 48ff1bbe4fe7988637a5eb9e2461a9d61564f2fa339b302b48a9e0f572721410
---

# Description

The noexec mount option specifies that the filesystem cannot contain executable binaries.[^cis-policy]

# Rationale

Since the /var/log/audit filesystem is only intended for audit logs, set this option to ensure that users cannot run executable binaries from /var/log/audit.[^cis-policy]

# Remediation

```text
IF the /var/log/audit partition exists, edit the /etc/fstab file and add noexec to the fourth field (mounting options) for the /var partition. Example: <device> /var/log/audit <fstype> defaults,rw,nosuid,nodev,noexec,relatime 0 0 Run the following command to remount /var/log/audit with the configured options: # mount -o remount /var/log/audit.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1204, T1204.002
- MITRE ATT&CK mitigations: M1022

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38516.
