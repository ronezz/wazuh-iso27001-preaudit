---
type: Check
title: 4.1.2.2 Ensure audit logs are not automatically deleted.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38595.
ids:
  cis: 4.1.2.2
  wazuh_check: 38595
  cis_csc_v8:
  - '8.3'
  cis_csc_v7:
  - '6.4'
  mitre_techniques:
  - T1562
  - T1562.006
  mitre_tactics:
  - TA0040
  mitre_mitigations:
  - M1053
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: a3d7bf10bbf05219c02d831c9f94b10d8847d65d6563879be205135c737127d7
---

# Description

The max_log_file_action setting determines how to handle the audit log file reaching the max file size. A value of keep_logs will rotate the logs but never delete old logs.[^cis-policy]

# Rationale

In high security contexts, the benefits of maintaining a long audit history exceed the cost of storing the audit history.[^cis-policy]

# Remediation

```text
Set the following parameter in /etc/audit/auditd.conf: max_log_file_action = keep_logs.
```

# Mappings

- CIS Controls v8: [8.3](../safeguards/csc-v8-8.3.md)
- MITRE ATT&CK techniques: T1562, T1562.006
- MITRE ATT&CK mitigations: M1053

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38595.
