---
type: Check
title: 5.5.3 Ensure default group for the root account is GID 0.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38669.
ids:
  cis: 5.5.3
  wazuh_check: 38669
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1548
  mitre_tactics:
  - TA0005
  mitre_mitigations:
  - M1026
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 329f7a24d45bf2cc6eb5cd0f03c5acbd2819dd4a5a5d867178d6779c2fee6f6b
---

# Description

The usermod command can be used to specify which group the root user belongs to. This affects permissions of files that are created by the root user.[^cis-policy]

# Rationale

Using GID 0 for the root account helps prevent root -owned files from accidentally becoming accessible to non-privileged users.[^cis-policy]

# Remediation

```text
Run the following command to set the root user default group to GID 0 : # usermod -g 0 root
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1548
- MITRE ATT&CK mitigations: M1026

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38669.
