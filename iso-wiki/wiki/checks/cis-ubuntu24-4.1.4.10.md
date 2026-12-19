---
type: Check
title: 4.1.4.10 Ensure audit tools belong to group root.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38612.
ids:
  cis: 4.1.4.10
  wazuh_check: 38612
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
content_sha256: 794c9548feb44ecc018ac95bea903404947e23eeb39d97e4d558bccc4bdc212d
---

# Description

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.[^cis-policy]

# Rationale

Protecting audit information includes identifying and protecting the tools used to view and manipulate log data. Protecting audit tools is necessary to prevent unauthorized operation on audit information.[^cis-policy]

# Remediation

```text
Run the following command to remove more permissive mode from the audit tools: # chmod go-w /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules Run the following command to change owner and group of the audit tools to root user and group: # chown root:root /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1083

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38612.
