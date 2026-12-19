---
type: Check
title: 4.1.4.6 Ensure audit configuration files are owned by root.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38608.
ids:
  cis: 4.1.4.6
  wazuh_check: 38608
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1070
  - T1070.002
  - T1083
  mitre_tactics:
  - TA0007
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: b3af5b3f5c6996c887184dc2073b1a06c4e157a7604e29964cdc6edc619d55ec
---

# Description

Audit configuration files control auditd and what events are audited.[^cis-policy]

# Rationale

Access to the audit configuration files could allow unauthorized personnel to prevent the auditing of critical events. Misconfigured audit configuration files may prevent the auditing of critical events or impact the system's performance by overwhelming the audit log. Misconfiguration of the audit configuration files may also make it more difficult to establish and investigate events relating to an incident.[^cis-policy]

# Remediation

```text
Run the following command to change ownership to root user: # find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -user root -exec chown root {} +
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1083

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38608.
