---
type: Check
title: 5.3.7 Ensure access to the su command is restricted.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38660.
ids:
  cis: 5.3.7
  wazuh_check: 38660
  cis_csc_v8:
  - '3.3'
  cis_csc_v7:
  - '14.6'
  mitre_techniques:
  - T1548
  mitre_tactics:
  - TA0005
  mitre_mitigations:
  - M1026
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: c12981e4559d982626dc851c9090d168906cceb37f2091cd1f39a575d83b47fa
---

# Description

The su command allows a user to run a command or shell as another user. The program has been superseded by sudo, which allows for more granular control over privileged access. Normally, the su command can be executed by any user. By uncommenting the pam_wheel.so statement in /etc/pam.d/su, the su command will only allow users in a specific groups to execute su. This group should be empty to reinforce the use of sudo for privileged access.[^cis-policy]

# Rationale

Restricting the use of su , and using sudo in its place, provides system administrators better control of the escalation of user privileges to execute privileged commands. The sudo utility also provides a better logging and audit mechanism, as it can log each command executed via sudo , whereas su can only record that a user executed the su program.[^cis-policy]

# Remediation

```text
Create an empty group that will be specified for use of the su command. The group should be named according to site policy. Example: # groupadd sugroup Add the following line to the /etc/pam.d/su file, specifying the empty group: auth required pam_wheel.so use_uid group=sugroup
```

# Mappings

- CIS Controls v8: [3.3](../safeguards/csc-v8-3.3.md)
- MITRE ATT&CK techniques: T1548
- MITRE ATT&CK mitigations: M1026

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38660.
