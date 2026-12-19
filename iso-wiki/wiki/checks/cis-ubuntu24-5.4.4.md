---
type: Check
title: 5.4.4 Ensure password hashing algorithm is up to date with the latest standards.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38664.
ids:
  cis: 5.4.4
  wazuh_check: 38664
  cis_csc_v8:
  - '3.11'
  cis_csc_v7:
  - '16.4'
  mitre_techniques:
  - T1003
  - T1003.008
  - T1110
  - T1110.002
  mitre_tactics:
  - TA0006
  mitre_mitigations:
  - M1041
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 2ab42c455f67804e3df1e02404ec75fe8a775b43f6b22e93521b971741ba5fcc
---

# Description

The commands below change password encryption to yescrypt. All existing accounts will need to perform a password change to upgrade the stored hashes to the new algorithm.[^cis-policy]

# Rationale

The yescrypt algorithm provides much stronger hashing than previous available algorithms, thus providing additional protection to the system by increasing the level of effort for an attacker to successfully determine passwords. Note: these change only apply to accounts configured on the local system.[^cis-policy]

# Remediation

```text
NOTE: Pay special attention to the configuration. Incorrect configuration can cause system lock outs. This is example configuration. You configuration may differ based on previous changes to the files. PAM: Edit the /etc/pam.d/common-password file and ensure that no hashing algorithm option for pam_unix.so is set: password [success=1 default=ignore] pam_unix.so obscure use_authtok try_first_pass remember=5. Login definitions: Edit /etc/login.defs and ensure that ENCRYPT_METHOD is set to yescrypt.
```

# Mappings

- CIS Controls v8: [3.11](../safeguards/csc-v8-3.11.md)
- MITRE ATT&CK techniques: T1003, T1003.008, T1110, T1110.002
- MITRE ATT&CK mitigations: M1041

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38664.
