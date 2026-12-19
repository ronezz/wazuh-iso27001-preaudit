---
type: Check
title: 2.2.16 Ensure rsync service is either not installed or masked.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38566.
ids:
  cis: 2.2.16
  wazuh_check: 38566
  cis_csc_v8:
  - '4.8'
  cis_csc_v7:
  - '9.2'
  mitre_techniques:
  - T1105
  - T1203
  - T1210
  - T1543
  - T1543.002
  - '1570'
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
content_sha256: 2138445851752f61dfec9f77c29dc5968e3c8c589f8c9696732aec5e2c187e0a
---

# Description

The rsync service can be used to synchronize files between systems over network links.[^cis-policy]

# Rationale

The rsync service presents a security risk as it uses unencrypted protocols for communication. The rsync package should be removed to reduce the attack area of the system.[^cis-policy]

# Remediation

```text
Run the following command to remove rsync: # apt purge rsync OR Run the following commands to stop and mask rsync: # systemctl stop rsync # systemctl mask rsync.
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1105, T1203, T1210, T1543, T1543.002, 1570
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38566.
