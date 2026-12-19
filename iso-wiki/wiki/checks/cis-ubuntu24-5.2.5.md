---
type: Check
title: 5.2.5 Ensure SSH LogLevel is appropriate.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38636.
ids:
  cis: 5.2.5
  wazuh_check: 38636
  cis_csc_v8:
  - '8.2'
  cis_csc_v7:
  - '6.2'
  - '6.3'
  mitre_techniques:
  - T1562
  - T1562.006
  mitre_tactics:
  - TA0005
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: f2261d28f3716305a84abc7d2073557d09a49487a6c6db345339aaf83c24b6e2
---

# Description

INFO level is the basic level that only records login activity of SSH users. In many situations, such as Incident Response, it is important to determine when a particular user was active on a system. The logout record can eliminate those users who disconnected, which helps narrow the field. VERBOSE level specifies that login and logout activity as well as the key fingerprint for any SSH key used for login will be logged. This information is important for SSH key management, especially in legacy environments.[^cis-policy]

# Rationale

SSH provides several logging levels with varying amounts of verbosity. DEBUG is specifically not recommended other than strictly for debugging SSH communications since it provides so much data that it is difficult to identify important security information.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: LogLevel VERBOSE OR LogLevel INFO
```

# Mappings

- CIS Controls v8: [8.2](../safeguards/csc-v8-8.2.md)
- MITRE ATT&CK techniques: T1562, T1562.006

# References

- https://www.ssh.com/ssh/sshd_config/

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38636.
