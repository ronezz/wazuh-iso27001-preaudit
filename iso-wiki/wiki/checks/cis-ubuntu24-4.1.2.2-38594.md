---
type: Check
title: 4.1.2.2 Ensure audit log storage size is configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38594.
ids:
  cis: 4.1.2.2
  wazuh_check: 38594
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
content_sha256: 1a4528ce1bda44d3c0b5c3682c54471a1b4904a07b024ed34e938a675b9f3121
---

# Description

Configure the maximum size of the audit log file. Once the log reaches the maximum size, it will be rotated and a new log file will be started.[^cis-policy]

# Rationale

It is important that an appropriate size is determined for log files so that they do not impact the system and audit data is not lost.[^cis-policy]

# Remediation

```text
Set the following parameter in /etc/audit/auditd.conf in accordance with site policy: max_log_file = <MB> Default Value: max_log_file = 8 Additional Information: The max_log_file parameter is measured in megabytes. Other methods of log rotation may be appropriate based on site policy. One example is time-based rotation strategies which don't have native support in auditd configurations. Manual audit of custom configurations should be evaluated for effectiveness and completeness.
```

# Mappings

- CIS Controls v8: [8.3](../safeguards/csc-v8-8.3.md)
- MITRE ATT&CK techniques: T1562, T1562.006
- MITRE ATT&CK mitigations: M1053

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38594.
