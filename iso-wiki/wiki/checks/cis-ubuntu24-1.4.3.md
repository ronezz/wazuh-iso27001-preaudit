---
type: Check
title: 1.4.3 Ensure authentication required for single user mode.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38529.
ids:
  cis: 1.4.3
  wazuh_check: 38529
  cis_csc_v8:
  - '5.2'
  cis_csc_v7:
  - '4.4'
  mitre_techniques:
  - T1548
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
content_sha256: 8180f553e6938a83a6f2fbaf6f15d5841f750a8cf7b1e732b728cc8fad14f963
---

# Description

Single user mode is used for recovery when the system detects an issue during boot or by manual selection from the bootloader.[^cis-policy]

# Rationale

Requiring authentication in single user mode prevents an unauthorized user from rebooting the system into single user to gain root privileges without credentials.[^cis-policy]

# Remediation

```text
Run the following command and follow the prompts to set a password for the root user: # passwd root.
```

# Mappings

- CIS Controls v8: [5.2](../safeguards/csc-v8-5.2.md)
- MITRE ATT&CK techniques: T1548
- MITRE ATT&CK mitigations: M1022

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38529.
