---
type: Check
title: 2.3.5 Ensure LDAP client is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38571.
ids:
  cis: 2.3.5
  wazuh_check: 38571
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1203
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
content_sha256: df205ffcc10f15ead6d35cba3253d5e9c267051a50d526a1ea1df57466c3b052
---

# Description

The Lightweight Directory Access Protocol (LDAP) was introduced as a replacement for NIS/YP. It is a service that provides a method for looking up information from a central database.[^cis-policy]

# Rationale

If the system will not need to act as an LDAP client, it is recommended that the software be removed to reduce the potential attack surface.[^cis-policy]

# Impact

Removing the LDAP client will prevent or inhibit using LDAP for authentication in your environment.[^cis-policy]

# Remediation

```text
Uninstall ldap-utils: # apt purge ldap-utils
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38571.
