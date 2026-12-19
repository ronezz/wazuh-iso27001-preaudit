---
type: Check
title: 4.2.1.1.1 Ensure systemd-journal-remote is installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38614.
ids:
  cis: 4.2.1.1.1
  wazuh_check: 38614
  cis_csc_v8:
  - '8.2'
  cis_csc_v7:
  - '6.2'
  - '6.3'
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
content_sha256: 4d2b759f5b16fdfe09ed5dd8f7af0481cb18be021799ecb98c17f92967a0c7ae
---

# Description

Journald (via systemd-journal-remote) supports the ability to send log events it gathers to a remote log host or to receive messages from remote hosts, thus enabling centralised log management.[^cis-policy]

# Rationale

Storing log data on a remote host protects log integrity from local attacks. If an attacker gains root access on the local system, they could tamper with or remove log data that is stored on the local system.[^cis-policy]

# Remediation

```text
Run the following command to install systemd-journal-remote: # apt install systemd-journal-remote
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1070, T1070.002, T1562, T1562.006
- MITRE ATT&CK mitigations: M1029

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38614.
