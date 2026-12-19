---
type: Check
title: 5.2.4 Ensure SSH access is limited.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38635.
ids:
  cis: 5.2.4
  wazuh_check: 38635
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '4.3'
  mitre_techniques:
  - T1021
  - T1021.004
  mitre_tactics:
  - TA0008
  mitre_mitigations:
  - M1018
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: dadfa34b02b8a71cdcd78a8835b341fa8a4f509c389c13f1fa6a86b4a3bcd4b3
---

# Description

There are several options available to limit which users and group can access the system via SSH. It is recommended that at least one of the following options be leveraged: - AllowUsers: > The AllowUsers variable gives the system administrator the option of allowing specific users to ssh into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by only allowing the allowed users to log in from a particular host, the entry can be specified in the form of user@host. - AllowGroups: > The AllowGroups variable gives the system administrator the option of allowing specific groups of users to ssh into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable. - DenyUsers: > The DenyUsers variable gives the system administrator the option of denying specific users to ssh into the system. The list consists of space separated user names. Numeric user IDs are not recognized with this variable. If a system administrator wants to restrict user access further by specifically denying a user's access from a particular host, the entry can be specified in the form of user@host. - DenyGroups: > The DenyGroups variable gives the system administrator the option of denying specific groups of users to ssh into the system. The list consists of space separated group names. Numeric group IDs are not recognized with this variable.[^cis-policy]

# Rationale

Restricting which users can remotely access the system via SSH will help ensure that only authorized users access the system.[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file or a included configuration file to set one or more of the parameter as follows: AllowUsers <userlist> OR AllowGroups <grouplist> OR DenyUsers <userlist> OR DenyGroups <grouplist>
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1021, T1021.004
- MITRE ATT&CK mitigations: M1018

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38635.
