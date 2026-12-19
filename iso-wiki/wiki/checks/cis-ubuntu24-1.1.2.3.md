---
type: Check
title: 1.1.2.3 Ensure noexec option set on /tmp partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38502.
ids:
  cis: 1.1.2.3
  wazuh_check: 38502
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
content_sha256: 0a720c80fe69c48dd7ac32916bcda4b32328819a97ef259395c2c93c8ff75323
---

# Description

The noexec mount option specifies that the filesystem cannot contain executable binaries.[^cis-policy]

# Rationale

Since the /tmp filesystem is only intended for temporary file storage, set this option to ensure that users cannot run executable binaries from /tmp.[^cis-policy]

# Remediation

```text
Edit the /etc/fstab file and add noexec to the fourth field (mounting options) for the /tmp partition. Example: <device> /tmp <fstype> defaults,rw,nosuid,nodev,noexec,relatime 0 0 Run the following command to remount /tmp with the configured options: # mount -o remount /tmp.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1204, T1204.002
- MITRE ATT&CK mitigations: M1022

# References

- See the fstab(5) manual page for more information.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38502.
