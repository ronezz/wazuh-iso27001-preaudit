---
type: Check
title: 5.3.1 Ensure sudo is installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38654.
ids:
  cis: 5.3.1
  wazuh_check: 38654
  cis_csc_v8:
  - '5.4'
  cis_csc_v7:
  - '4.3'
  mitre_techniques:
  - T1078
  - T1078.003
  mitre_tactics:
  - TA0001
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 6f47077be8c6651ada4c73acb7fe48f0b3571d6fe86249a40aac5b072268f703
---

# Description

sudo allows a permitted user to execute a command as the superuser or another user, as specified by the security policy. The invoking user's real (not effective) user ID is used to determine the user name with which to query the security policy.[^cis-policy]

# Rationale

sudo supports a plug-in architecture for security policies and input/output logging. Third parties can develop and distribute their own policy and I/O logging plug-ins to work seamlessly with the sudo front end. The default security policy is sudoers, which is configured via the file /etc/sudoers and any entries in /etc/sudoers.d. The security policy determines what privileges, if any, a user has to run sudo. The policy may require that users authenticate themselves with a password or another authentication mechanism. If authentication is required, sudo will exit if the user's password is not entered within a configurable time limit. This limit is policy-specific.[^cis-policy]

# Remediation

```text
First determine is LDAP functionality is required. If so, then install sudo-ldap, else install  sudo. Example: # apt install sudo
```

# Mappings

- CIS Controls v8: [5.4](../safeguards/csc-v8-5.4.md)
- MITRE ATT&CK techniques: T1078, T1078.003

# References

- SUDO(8)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38654.
