---
type: Check
title: 5.2.19 Ensure SSH MaxStartups is configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38650.
ids:
  cis: 5.2.19
  wazuh_check: 38650
  cis_csc_v8:
  - '4.1'
  cis_csc_v7:
  - '5.1'
  mitre_techniques:
  - T1499
  - T1499.002
  mitre_tactics:
  - TA0040
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 908bb9b44249256698e6024bbb81e45048c47321406899b28b2f2bee33621aa3
---

# Description

The MaxStartups parameter specifies the maximum number of concurrent unauthenticated connections to the SSH daemon.[^cis-policy]

# Rationale

To protect a system from denial of service due to a large number of pending authentication connection attempts, use the rate limiting function of MaxStartups to protect availability of sshd logins and prevent overwhelming the daemon.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: MaxStartups 10:30:60
```

# Mappings

- CIS Controls v8: [4.1](../safeguards/csc-v8-4.1.md)
- MITRE ATT&CK techniques: T1499, T1499.002

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38650.
