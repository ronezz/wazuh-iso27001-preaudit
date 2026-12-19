---
type: Check
title: 5.2.18 Ensure SSH MaxAuthTries is set to 4 or less.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38649.
ids:
  cis: 5.2.18
  wazuh_check: 38649
  cis_csc_v8:
  - '8.5'
  cis_csc_v7:
  - '16.13'
  mitre_techniques:
  - T1110
  - T1110.001
  - T1110.003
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
content_sha256: 874c7fbdacf778185181fbd2911822c8249127b8c1888ec44f9301a33f5d038a
---

# Description

The MaxAuthTries parameter specifies the maximum number of authentication attempts permitted per connection. When the login failure count reaches half the number, error messages will be written to the syslog file detailing the login failure.[^cis-policy]

# Rationale

Setting the MaxAuthTries parameter to a low number will minimize the risk of successful brute force attacks to the SSH server. While the recommended setting is 4, set the number based on site policy.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: MaxAuthTries 4
```

# Mappings

- CIS Controls v8: [8.5](../safeguards/csc-v8-8.5.md)
- MITRE ATT&CK techniques: T1110, T1110.001, T1110.003
- MITRE ATT&CK mitigations: M1036

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38649.
