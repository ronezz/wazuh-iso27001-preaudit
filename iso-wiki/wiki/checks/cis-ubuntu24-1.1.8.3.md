---
type: Check
title: 1.1.8.3 Ensure nosuid option set on /dev/shm partition.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38524.
ids:
  cis: 1.1.8.3
  wazuh_check: 38524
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
content_sha256: 7f3863b4aed856c3163edc919baafdfc79f8eef943f07879937d2c76b0360f59
---

# Description

The nosuid mount option specifies that the filesystem cannot contain setuid files.[^cis-policy]

# Rationale

Setting this option on a file system prevents users from introducing privileged programs onto the system and allowing non-root users to execute them.[^cis-policy]

# Remediation

```text
Edit the /etc/fstab file and add nosuid to the fourth field (mounting options) for the /dev/shm partition. See the fstab(5) manual page for more information. Run the following command to remount /dev/shm using the updated options from /etc/fstab: # mount -o remount /dev/shm Additional Information: Some distributions mount /dev/shm through other means and require /dev/shm to be added to /etc/fstab even though it is already being mounted on boot. Others may configure /dev/shm in other locations and may override /etc/fstab configuration. Consult the documentation appropriate for your distribution.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1548, T1548.001
- MITRE ATT&CK mitigations: M1038

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38524.
