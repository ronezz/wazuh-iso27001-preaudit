---
type: Check
title: 5.3.2 Ensure sudo commands use pty.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38655.
ids:
  cis: 5.3.2
  wazuh_check: 38655
  cis_csc_v8:
  - '5.4'
  cis_csc_v7:
  - '5.1'
  mitre_techniques:
  - T1548
  - T1548.003
  mitre_tactics:
  - TA0003
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 95a60a3a2c6643ddfa7db3a475b5631620770280f4d7ece2fd6069cdd170f143
---

# Description

sudo can be configured to run only from a pseudo terminal (pseudo-pty).[^cis-policy]

# Rationale

Attackers can run a malicious program using sudo which would fork a background process that remains even when the main program has finished executing.[^cis-policy]

# Impact

WARNING: Editing the sudo configuration incorrectly can cause sudo to stop functioning. Always use visudo to modify sudo configuration files.[^cis-policy]

# Remediation

```text
Edit the file /etc/sudoers with visudo or a file in /etc/sudoers.d/ with visudo -f <PATH TO FILE> and add the following line: Defaults use_pty
```

# Mappings

- CIS Controls v8: [5.4](../safeguards/csc-v8-5.4.md)
- MITRE ATT&CK techniques: T1548, T1548.003

# References

- SUDO(8)
- VISUDO(8)"

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38655.
