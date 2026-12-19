---
type: Check
title: 1.6.1.1 Ensure AppArmor is installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38533.
ids:
  cis: 1.6.1.1
  wazuh_check: 38533
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1068
  - T1565
  - T1565.001
  - T1565.003
  mitre_tactics:
  - TA0003
  mitre_mitigations:
  - M1026
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: fe110733cc44dc35f72deec9e86f9179133c55fac02b30ff06d578f68448a3bf
---

# Description

AppArmor provides Mandatory Access Controls.[^cis-policy]

# Rationale

Without a Mandatory Access Control system installed only the default Discretionary Access Control system will be available.[^cis-policy]

# Remediation

```text
Install AppArmor. # apt install apparmor.
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1068, T1565, T1565.001, T1565.003
- MITRE ATT&CK mitigations: M1026

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38533.
