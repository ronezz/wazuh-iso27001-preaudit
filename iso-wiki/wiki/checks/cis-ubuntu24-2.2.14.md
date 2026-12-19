---
type: Check
title: 2.2.14 Ensure NIS Server is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38564.
ids:
  cis: 2.2.14
  wazuh_check: 38564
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
content_sha256: 28ae587732b2927f66481af6821755e74413789e4795b4346d873db2be4a55b4
---

# Description

The Network Information Service (NIS) (formally known as Yellow Pages) is a clientserver directory service protocol for distributing system configuration files. The NIS server is a collection of programs that allow for the distribution of configuration files.[^cis-policy]

# Rationale

The NIS service is inherently an insecure system that has been vulnerable to DOS attacks, buffer overflows and has poor authentication for querying NIS maps. NIS generally has been replaced by such protocols as Lightweight Directory Access Protocol (LDAP). It is recommended that the service be removed and other, more secure services be used.[^cis-policy]

# Remediation

```text
Run the following command to remove nis: # apt purge nis.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38564.
