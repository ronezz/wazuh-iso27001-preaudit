---
type: Check
title: 5.4.1 Ensure password creation requirements are configured.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38661.
ids:
  cis: 5.4.1
  wazuh_check: 38661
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
  - T1110.001
  - T1110.002
  - T1110.003
  mitre_tactics:
  - TA0006
  mitre_mitigations:
  - M1027
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 3494b6ab694889b4c6315f48f2fe80906eaa51b09003cd5d73be6499d47bf2f3
---

# Description

The pam_pwquality.so module checks the strength of passwords. It performs checks such as making sure a password is not a dictionary word, it is a certain length, contains a mix of characters (e.g. alphabet, numeric, other) and more. The following options are set in the /etc/security/pwquality.conf file: - Password Length: > minlen = 14 - password must be 14 characters or more - Password complexity: > minclass = 4 - The minimum number of required classes of characters for the new password (digits, uppercase, lowercase, others) OR > dcredit = -1 - provide at least one digit > ucredit = -1 - provide at least one uppercase character > ocredit = -1 - provide at least one special character > lcredit = -1 - provide at least one lowercase character.[^cis-policy]

# Rationale

Strong passwords protect systems from being hacked through brute force methods.[^cis-policy]

# Remediation

```text
The following setting is a recommend example policy. Alter these values to conform to your own organization's password policies. Run the following command to install the pam_pwquality module: # apt install libpam-pwquality Edit the file /etc/security/pwquality.conf and add or modify the following line for password length to conform to site policy: minlen = 14 Edit the file /etc/security/pwquality.conf and add or modify the following line for password complexity to conform to site policy: Option 1: minclass = 4 Option 2: dcredit = -1 ucredit = -1 ocredit = -1 lcredit = -1
```

# Mappings

- CIS Controls v8: [5.2](../safeguards/csc-v8-5.2.md)
- MITRE ATT&CK techniques: T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.001, T1110.002, T1110.003
- MITRE ATT&CK mitigations: M1027

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38661.
