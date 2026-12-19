---
type: Check
title: 4.2.1.5 Ensure journald is not configured to send logs to rsyslog.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38619.
ids:
  cis: 4.2.1.5
  wazuh_check: 38619
  cis_csc_v8:
  - '8.2'
  - '8.9'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  - '6.5'
  mitre_techniques:
  - T1070
  - T1070.002
  - T1562
  - T1562.006
  mitre_tactics:
  - TA0040
  mitre_mitigations:
  - M1029
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 74ee9f06e035a8c80d1cee18cd14299c63f298e5b9038047545d5d383bad3e6d
---

# Description

Data from journald should be kept in the confines of the service and not forwarded on to other services.[^cis-policy]

# Rationale

IF journald is the method for capturing logs, all logs of the system should be handled by journald and not forwarded to other logging mechanisms.[^cis-policy]

# Remediation

```text
Edit the /etc/systemd/journald.conf file and ensure that ForwardToSyslog=yes is removed. Restart the service: # systemctl restart systemd-journald
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md), [8.9](../safeguards/csc-v8-8.9.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1562, T1562.006
- MITRE ATT&CK mitigations: M1029

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38619.
