---
type: Check
title: 6.2.1 Ensure accounts in /etc/passwd use shadowed passwords.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38678.
ids:
  cis: 6.2.1
  wazuh_check: 38678
  cis_csc_v8:
  - '3.11'
  cis_csc_v7:
  - '16.4'
  mitre_techniques:
  - T1003
  - T1003.008
  mitre_tactics:
  - TA0003
  mitre_mitigations:
  - M1027
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 12856528c79eee90ea8b78b039b963049425eecf70bb2d751fbeebbf38b4a4c5
---

# Description

Local accounts can uses shadowed passwords. With shadowed passwords, The passwords are saved in shadow password file, /etc/shadow, encrypted by a salted oneway hash. Accounts with a shadowed password have an x in the second field in /etc/passwd.[^cis-policy]

# Rationale

The /etc/passwd file also contains information like user ID's and group ID's that are used by many system programs. Therefore, the /etc/passwd file must remain world readable. In spite of encoding the password with a randomly-generated one-way hash function, an attacker could still break the system if they got access to the /etc/passwd file. This can be mitigated by using shadowed passwords, thus moving the passwords in the /etc/passwd file to /etc/shadow. The /etc/shadow file is set so only root will be able to read and write. This helps mitigate the risk of an attacker gaining access to the encoded passwords with which to perform a dictionary attack. Note: All accounts must have passwords or be locked to prevent the account from being used by an unauthorized user. A user account with an empty second field in /etc/passwd allows the account to be logged into by providing only the username.[^cis-policy]

# Remediation

```text
Run the following command to set accounts to use shadowed passwords: # sed -e 's/^\([a-zA-Z0-9_]*\):[^:]*:/\1:x:/' -i /etc/passwd Investigate to determine if the account is logged in and what it is being used for, to determine if it needs to be forced off.
```

# Mappings

- CIS Controls v8: [3.11](../safeguards/csc-v8-3.11.md)
- MITRE ATT&CK techniques: T1003, T1003.008
- MITRE ATT&CK mitigations: M1027

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38678.
