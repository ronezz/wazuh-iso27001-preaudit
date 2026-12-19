---
type: Check
title: 2.3.2 Ensure rsh client is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38568.
ids:
  cis: 2.3.2
  wazuh_check: 38568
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
content_sha256: f78503d5102c582251ca5c92b43a7c7a4c651cfb9c5befd3130828757fbafbec
---

# Description

The rsh-client package contains the client commands for the rsh services.[^cis-policy]

# Rationale

These legacy clients contain numerous security exposures and have been replaced with the more secure SSH package. Even if the server is removed, it is best to ensure the clients are also removed to prevent users from inadvertently attempting to use these commands and therefore exposing their credentials. Note that removing the rsh package removes the clients for rsh, rcp and rlogin.[^cis-policy]

# Impact

Many insecure service clients are used as troubleshooting tools and in testing environments. Uninstalling them can inhibit capability to test and troubleshoot. If they are required it is advisable to remove the clients after use to prevent accidental or intentional misuse.[^cis-policy]

# Remediation

```text
Uninstall rsh: # apt purge rsh-client
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1040, T1203, T1543, T1543.002
- MITRE ATT&CK mitigations: M1041, M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38568.
