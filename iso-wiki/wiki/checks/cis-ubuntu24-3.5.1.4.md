---
type: Check
title: 3.5.1.4 Ensure ufw loopback traffic is configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38576.
ids:
  cis: 3.5.1.4
  wazuh_check: 38576
  cis_csc_v8:
  - '4.4'
  - '4.5'
  cis_csc_v7:
  - '9.4'
  mitre_techniques:
  - T1562
  - T1562.004
  mitre_tactics:
  - TA0011
  mitre_mitigations:
  - M1031
  - M1037
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 7ab3f997236c93f3ff963dd61dbb0ea7876ca01ae4b76dc3575dd061eb29b1c7
---

# Description

Configure the loopback interface to accept traffic. Configure all other interfaces to deny traffic to the loopback network (127.0.0.0/8 for IPv4 and ::1/128 for IPv6).[^cis-policy]

# Rationale

Loopback traffic is generated between processes on machine and is typically critical to operation of the system. The loopback interface is the only place that loopback network (127.0.0.0/8 for IPv4 and ::1/128 for IPv6) traffic should be seen, all other interfaces should ignore traffic on this network as an anti-spoofing measure.[^cis-policy]

# Remediation

```text
Run the following commands to implement the loopback rules: # ufw allow in on lo # ufw allow out on lo # ufw deny in from 127.0.0.0/8 # ufw deny in from ::1
```

# Mappings

- CIS Controls v8: [4.4](../safeguards/csc-v8-4.4.md), [4.5](../safeguards/csc-v8-4.5.md)
- MITRE ATT&CK techniques: T1562, T1562.004
- MITRE ATT&CK mitigations: M1031, M1037

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38576.
