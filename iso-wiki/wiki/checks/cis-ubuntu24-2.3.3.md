---
type: Check
title: 2.3.3 Ensure talk client is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38569.
ids:
  cis: 2.3.3
  wazuh_check: 38569
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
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
content_sha256: 80d6efbb337d98ab879023ffe35b75e90c8133c9396fb0a7428112bd2ef2e4ad
---

# Description

The talk software makes it possible for users to send and receive messages across systems through a terminal session. The talk client, which allows initialization of talk sessions, is installed by default.[^cis-policy]

# Rationale

The software presents a security risk as it uses unencrypted protocols for communication.[^cis-policy]

# Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.[^cis-policy]

# Remediation

```text
Uninstall talk: # apt purge talk
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1543, T1543.002
- MITRE ATT&CK mitigations: M1041, M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38569.
