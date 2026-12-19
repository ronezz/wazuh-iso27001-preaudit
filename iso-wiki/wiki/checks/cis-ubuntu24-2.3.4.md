---
type: Check
title: 2.3.4 Ensure telnet client is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38570.
ids:
  cis: 2.3.4
  wazuh_check: 38570
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1040
  - T1203
  - T1543
  - T1543.002
  mitre_tactics:
  - TA0006
  - TA0008
  mitre_mitigations:
  - M1041
  - M1042
sources:
- id: cis-policy
  resource: ../../sources/cis/cis-ubuntu24-04-policy.md
status: stable
generated:
  by: compile_wiki.py
  at: '2026-12-19'
content_sha256: 00bde9945f27520199acbb191fb0b1f6f362f465276899d4c07982f12f38308c
---

# Description

The telnet package contains the telnet client, which allows users to start connections to other systems via the telnet protocol.[^cis-policy]

# Rationale

The telnet protocol is insecure and unencrypted. The use of an unencrypted transmission medium could allow an unauthorized user to steal credentials. The ssh package provides an encrypted session and stronger security and is included in most Linux distributions.[^cis-policy]

# Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.[^cis-policy]

# Remediation

```text
Uninstall telnet: # apt purge telnet
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1040, T1203, T1543, T1543.002
- MITRE ATT&CK mitigations: M1041, M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38570.
