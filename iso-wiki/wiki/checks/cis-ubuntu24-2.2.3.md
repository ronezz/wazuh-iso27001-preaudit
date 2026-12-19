---
type: Check
title: 2.2.3 Ensure CUPS is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38553.
ids:
  cis: 2.2.3
  wazuh_check: 38553
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1203
  - T1210
  - T1543
  - T1543.002
  mitre_tactics:
  - TA0008
  mitre_mitigations:
  - M1042
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: f9e90e067f146458ee00561350c50f5f649c067ed61483675605d43e1ed0cf2c
---

# Description

The Common Unix Print System (CUPS) provides the ability to print to both local and network printers. A system running CUPS can also accept print jobs from remote systems and print them to local printers. It also provides a web based remote administration capability.[^cis-policy]

# Rationale

If the system does not need to print jobs or accept print jobs from other systems, it is recommended that CUPS be removed to reduce the potential attack surface.[^cis-policy]

# Impact

Removing CUPS will prevent printing from the system, a common task for workstation systems.[^cis-policy]

# Remediation

```text
Run one of the following commands to remove cups : # apt purge cups
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

# References

- http://www.cups.org

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38553.
