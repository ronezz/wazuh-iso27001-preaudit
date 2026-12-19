---
type: Check
title: 5.5.1.2 Ensure password expiration is 365 days or less.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38666.
ids:
  cis: 5.5.1.2
  wazuh_check: 38666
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
  - T1110.004
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 65957bf69e4c5e5cbb208d075bb5383703201d51c0feb633425da054728d33f4
---

# Description

The PASS_MAX_DAYS parameter in /etc/login.defs allows an administrator to force passwords to expire once they reach a defined age.[^cis-policy]

# Rationale

The window of opportunity for an attacker to leverage compromised credentials or successfully compromise credentials via an online brute force attack is limited by the age of the password. Therefore, reducing the maximum age of a password also reduces an attacker's window of opportunity. It is recommended that the PASS_MAX_DAYS parameter does not exceed 365 days and is greater than the value of PASS_MIN_DAYS.[^cis-policy]

# Remediation

```text
Set the PASS_MAX_DAYS parameter to conform to site policy in /etc/login.defs : PASS_MAX_DAYS 365 Modify user parameters for all users with a password set to match: # chage --maxdays 365 <user>
```

# Mappings

- CIS Controls v8: [5.2](../safeguards/csc-v8-5.2.md)
- MITRE ATT&CK techniques: T1078, T1078.001, T1078.002, T1078.003, T1078.004, T1110, T1110.001, T1110.002, T1110.003, T1110.004

# References

- https://www.cisecurity.org/white-papers/cis-password-policy-guide/

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38666.
