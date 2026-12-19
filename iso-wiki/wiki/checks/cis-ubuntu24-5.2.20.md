---
type: Check
title: 5.2.20 Ensure SSH MaxSessions is set to 10 or less.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38651.
ids:
  cis: 5.2.20
  wazuh_check: 38651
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
content_sha256: 09e516c9c14986134e96c2a663898efbbea8ddf512d38952749f70fe83148748
---

# Description

The MaxSessions parameter specifies the maximum number of open sessions permitted from a given connection.[^cis-policy]

# Rationale

To protect a system from denial of service due to a large number of concurrent sessions, use the rate limiting function of MaxSessions to protect availability of sshd logins and prevent overwhelming the daemon.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: MaxSessions 10
```

# Mappings

- MITRE ATT&CK techniques: T1499, T1499.002

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38651.
