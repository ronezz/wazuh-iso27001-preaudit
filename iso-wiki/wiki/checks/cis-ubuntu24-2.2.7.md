---
type: Check
title: 2.2.7 Ensure DNS Server is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38557.
ids:
  cis: 2.2.7
  wazuh_check: 38557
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
content_sha256: 2d0d3b92823e3e6ab4c18f55435464f2b37396c369d8a9e515d054dc5096e363
---

# Description

The Domain Name System (DNS) is a hierarchical naming system that maps names to IP addresses for computers, services and other resources connected to a network.[^cis-policy]

# Rationale

Unless a system is specifically designated to act as a DNS server, it is recommended that the package be deleted to reduce the potential attack surface.[^cis-policy]

# Remediation

```text
Run the following commands to disable DNS server: # apt purge bind9
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38557.
