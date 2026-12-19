---
type: Check
title: 1.1.4.2 Ensure noexec option set on /var/tmp partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38508.
ids:
  cis: 1.1.4.2
  wazuh_check: 38508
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
content_sha256: 6964070a34018d2da52d85e71f396b1144da3a901a0da29aabe0691a4f746746
---

# Description

The noexec mount option specifies that the filesystem cannot contain executable binaries.[^cis-policy]

# Rationale

Since the /var/tmp filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from /var/tmp.[^cis-policy]

# Remediation

```text
IF the /var/tmp partition exists, edit the /etc/fstab file and add noexec to the fourth field (mounting options) for the /var/tmp partition. Example: <device> /var/tmp 0 <fstype> defaults,rw,nosuid,nodev,noexec,relatime 0 Run the following command to remount /var/tmp with the configured options: # mount -o remount /var/tmp.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1204, T1204.002
- MITRE ATT&CK mitigations: M1022

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38508.
