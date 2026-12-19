---
type: Check
title: 4.1.4.5 Ensure audit configuration files are 640 or more restrictive.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38607.
ids:
  cis: 4.1.4.5
  wazuh_check: 38607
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
content_sha256: d7b8861f57f0bf0be0c5e96bef38cfbf89c5d089ea1bf51fdd6c802b16fb2735
---

# Description

Audit configuration files control auditd and what events are audited.[^cis-policy]

# Rationale

Access to the audit configuration files could allow unauthorized personnel to prevent the auditing of critical events. Misconfigured audit configuration files may prevent the auditing of critical events or impact the system's performance by overwhelming the audit log. Misconfiguration of the audit configuration files may also make it more difficult to establish and investigate events relating to an incident.[^cis-policy]

# Remediation

```text
Run the following command to remove more permissive mode than 0640 from the audit configuration files: # find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) -exec chmod u-x,g-wx,o-rwx {} +
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1083

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38607.
