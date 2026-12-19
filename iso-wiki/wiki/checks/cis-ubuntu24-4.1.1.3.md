---
type: Check
title: 4.1.1.3 Ensure auditing for processes that start prior to auditd is enabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38592.
ids:
  cis: 4.1.1.3
  wazuh_check: 38592
  cis_csc_v8:
  - '8.2'
  cis_csc_v7:
  - '6.2'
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
content_sha256: 6268f64b694dac3cd500145bea00a4a24df38558e141112db14ff1f00cf087c5
---

# Description

Configure grub2 so that processes that are capable of being audited can be audited even if they start up prior to auditd startup.[^cis-policy]

# Rationale

Audit events need to be captured on processes that start up prior to auditd , so that potential malicious activity cannot go undetected.[^cis-policy]

# Remediation

```text
Edit /etc/default/grub and add audit=1 to GRUB_CMDLINE_LINUX: Example: GRUB_CMDLINE_LINUX="audit=1" Run the following command to update the grub2 configuration: # update-grub.
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1562, T1562.001

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38592.
