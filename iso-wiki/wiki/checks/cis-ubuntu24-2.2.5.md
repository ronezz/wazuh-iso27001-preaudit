---
type: Check
title: 2.2.5 Ensure LDAP server is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38555.
ids:
  cis: 2.2.5
  wazuh_check: 38555
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1203
  - T1210
  - T1543
  - T1543.002
  mitre_tactics:
  - TA0008
  mitre_mitigations:
  - M1042
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 5f254780b49129a98fed5395d030eac61b6f76ee3360998de01e7afc97a27f92
---

# Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.[^cis-policy]

# Rationale

If the system will not need to act as an LDAP server, it is recommended that the software be removed to reduce the potential attack surface.[^cis-policy]

# Remediation

```text
Run one of the following commands to remove slapd: # apt purge slapd
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

# References

- http://www.openldap.org.

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38555.
