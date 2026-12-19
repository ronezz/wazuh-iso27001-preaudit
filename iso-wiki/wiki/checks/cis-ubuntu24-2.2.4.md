---
type: Check
title: 2.2.4 Ensure DHCP Server is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38554.
ids:
  cis: 2.2.4
  wazuh_check: 38554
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
content_sha256: f80ae1d5b5752e33d37a5fb60f695999e035f04df7a1cdfbfc9eb0b82e46a7a2
---

# Description

The Dynamic Host Configuration Protocol (DHCP) is a service that allows machines to be dynamically assigned IP addresses.[^cis-policy]

# Rationale

Unless a system is specifically set up to act as a DHCP server, it is recommended that this package be removed to reduce the potential attack surface.[^cis-policy]

# Remediation

```text
Run the following command to remove isc-dhcp-server: # apt purge isc-dhcp-server.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1210, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

# References

- http://www.isc.org/software/dhcp

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38554.
