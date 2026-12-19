---
type: Check
title: 5.2.21 Ensure SSH LoginGraceTime is set to one minute or less.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38652.
ids:
  cis: 5.2.21
  wazuh_check: 38652
  cis_csc_v8:
  - '4.1'
  cis_csc_v7:
  - '5.1'
  mitre_techniques:
  - T1110
  - T1110.001
  - T1110.003
  - T1110.004
  - T1499
  - T1499.002
  mitre_tactics:
  - TA0006
  mitre_mitigations:
  - M1036
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 8499bc7667652c0c741c18c859e5a8085b023a51536fc8b05f873714831106b8
---

# Description

The LoginGraceTime parameter specifies the time allowed for successful authentication to the SSH server. The longer the Grace period is the more open unauthenticated connections can exist. Like other session controls in this session the Grace Period should be limited to appropriate organizational limits to ensure the service is available for needed access.[^cis-policy]

# Rationale

Setting the LoginGraceTime parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. It will also limit the number of concurrent unauthenticated connections. While the recommended setting is 60 seconds (1 Minute), set the number based on site policy.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: LoginGraceTime 60
```

# Mappings

- CIS Controls v8: [4.1](../safeguards/csc-v8-4.1.md)
- MITRE ATT&CK techniques: T1110, T1110.001, T1110.003, T1110.004, T1499, T1499.002
- MITRE ATT&CK mitigations: M1036

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38652.
