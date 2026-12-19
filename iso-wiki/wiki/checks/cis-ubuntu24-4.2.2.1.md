---
type: Check
title: 4.2.2.1 Ensure rsyslog is installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38620.
ids:
  cis: 4.2.2.1
  wazuh_check: 38620
  cis_csc_v8:
  - '8.2'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  mitre_techniques:
  - T1005
  - T1070
  - T1070.002
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 6344d7356c48a4683694891aac2b21b377f16a2eb35cdae315fcd6d904b72d4a
---

# Description

The rsyslog software is recommended in environments where journald does not meet operation requirements.[^cis-policy]

# Rationale

The security enhancements of rsyslog such as connection-oriented (i.e. TCP) transmission of logs, the option to log to database formats, and the encryption of log data en route to a central logging server) justify installing and configuring the package.[^cis-policy]

# Remediation

```text
Run the following command to install rsyslog: # apt install rsyslog.
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1005, T1070, T1070.002

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38620.
