---
type: Check
title: 5.4.3 Ensure password reuse is limited.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38663.
ids:
  cis: 5.4.3
  wazuh_check: 38663
  cis_csc_v8:
  - '5.2'
  cis_csc_v7:
  - '4.4'
  mitre_techniques:
  - T1078
  - T1078.001
  - T1078.002
  - T1078.003
  - T1078.004
  - T1110
  - T1110.004
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: f4ffbb6e81c3e87d955cac631a2893885e84e92c4a2680a992d6de1a3a733273
---

# Description

The /etc/security/opasswd file stores the users' old passwords and can be checked to ensure that users are not recycling recent passwords.[^cis-policy]

# Rationale

Forcing users not to reuse their past 5 passwords make it less likely that an attacker will be able to guess the password.[^cis-policy]

# Remediation

```text
NOTE: Pay special attention to the configuration. Incorrect configuration can cause system lock outs. This is example configuration. You configuration may differ based on previous changes to the files. Edit the /etc/pam.d/common-password file to include the remember option and conform to site policy as shown: password [success=1 default=ignore] pam_unix.so obscure use_authtok try_first_pass yescrypt remember=5
```

# Mappings

- CIS Controls v8: [5.2](../safeguards/csc-v8-5.2.md)
- MITRE ATT&CK techniques: T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.004

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38663.
