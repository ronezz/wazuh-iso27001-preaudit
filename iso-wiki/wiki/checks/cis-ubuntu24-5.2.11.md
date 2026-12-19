---
type: Check
title: 5.2.11 Ensure SSH IgnoreRhosts is enabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38642.
ids:
  cis: 5.2.11
  wazuh_check: 38642
  cis_csc_v8:
  - '4.1'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1078
  - T1078.001
  - T1078.003
  mitre_tactics:
  - TA0001
  mitre_mitigations:
  - M1027
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: e9c8f8ef92cce6539c399485bc2a338e0084c6452e93d4d60518b904d2638ea9
---

# Description

The IgnoreRhosts parameter specifies that .rhosts and .shosts files will not be used in RhostsRSAAuthentication or HostbasedAuthentication.[^cis-policy]

# Rationale

Setting this parameter forces users to enter a password when authenticating with SSH.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: IgnoreRhosts yes
```

# Mappings

- CIS Controls v8: [4.1](../safeguards/csc-v8-4.1.md)
- MITRE ATT&CK techniques: T1078, T1078.001, T1078.003
- MITRE ATT&CK mitigations: M1027

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38642.
