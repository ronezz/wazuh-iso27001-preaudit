---
type: Check
title: 4.1.1.2 Ensure auditd service is enabled and active.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38591.
ids:
  cis: 4.1.1.2
  wazuh_check: 38591
  cis_csc_v8:
  - '8.2'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  mitre_techniques:
  - T1562
  - T1562.001
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 10f1b849f11d3e7784d976335f932079305acfeda8c172e2ab437f8b7d6574f4
---

# Description

Turn on the auditd daemon to record system events.[^cis-policy]

# Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.[^cis-policy]

# Remediation

```text
Run the following command to enable and start auditd: # systemctl --now enable auditd.
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1562, T1562.001

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38591.
