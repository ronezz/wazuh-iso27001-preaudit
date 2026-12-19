---
type: Check
title: 4.2.1.2 Ensure journald service is enabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38616.
ids:
  cis: 4.2.1.2
  wazuh_check: 38616
  cis_csc_v8:
  - '8.2'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  mitre_techniques:
  - T1070
  - T1070.002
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
content_sha256: 7ba752ac0eaf20bae1aa96f1dfaece7d815b6bec318a1b1bb45aa89c902ea222
---

# Description

Ensure that the systemd-journald service is enabled to allow capturing of logging events.[^cis-policy]

# Rationale

If the systemd-journald service is not enabled to start on boot, the system will not capture logging events.[^cis-policy]

# Remediation

```text
By default the systemd-journald service does not have an [Install] section and thus cannot be enabled / disabled. It is meant to be referenced as Requires or Wants by other unit files. As such, if the status of systemd-journald is not static, investigate why.
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1562, T1562.001

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38616.
