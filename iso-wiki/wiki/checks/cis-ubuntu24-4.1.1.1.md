---
type: Check
title: 4.1.1.1 Ensure auditd is installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38590.
ids:
  cis: 4.1.1.1
  wazuh_check: 38590
  cis_csc_v8:
  - '8.5'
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
content_sha256: abe2a3fa08f995912cc01f13ac9f81c80d819527ac1805bf9bed7b4bc53cbfd8
---

# Description

auditd is the userspace component to the Linux Auditing System. It's responsible for writing audit records to the disk.[^cis-policy]

# Rationale

The capturing of system events provides system administrators with information to allow them to determine if unauthorized access to their system is occurring.[^cis-policy]

# Remediation

```text
Run the following command to Install auditd # apt install auditd audispd-plugins.
```

# Mappings

- CIS Controls v8: [8.5](../safeguards/csc-v8-8.5.md)
- MITRE ATT&CK techniques: T1562, T1562.001

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38590.
