---
type: Check
title: 5.3.3 Ensure sudo log file exists.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38656.
ids:
  cis: 5.3.3
  wazuh_check: 38656
  cis_csc_v8:
  - '8.5'
  cis_csc_v7:
  - '6.3'
  mitre_techniques:
  - T1562
  - T1562.006
  mitre_tactics:
  - TA0004
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: ac825dd09ade35e3cff3c4c71b411fdfda36bb5839a7d820a48dd047befe7237
---

# Description

sudo can use a custom log file.[^cis-policy]

# Rationale

A sudo log file simplifies auditing of sudo commands.[^cis-policy]

# Impact

WARNING: Editing the sudo configuration incorrectly can cause sudo to stop functioning. Always use visudo to modify sudo configuration files.[^cis-policy]

# Remediation

```text
Edit the file /etc/sudoers or a file in /etc/sudoers.d/ with visudo or visudo -f <PATH TO FILE> and add the following line: Example: Defaults logfile='/var/log/sudo.log'
```

# Mappings

- CIS Controls v8: [8.5](../safeguards/csc-v8-8.5.md)
- MITRE ATT&CK techniques: T1562, T1562.006

# References

- SUDO(8)
- VISUDO(8)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38656.
