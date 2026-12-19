---
type: Check
title: 2.3.6 Ensure RPC is not installed.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38572.
ids:
  cis: 2.3.6
  wazuh_check: 38572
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
content_sha256: e3a9e03344289a411d1a963615de1159ca69acdd78edc44eb8d31d18d9c445d9
---

# Description

Remote Procedure Call (RPC) is a method for creating low level client server applications across different system architectures. It requires an RPC compliant client listening on a network port. The supporting package is rpcbind.[^cis-policy]

# Rationale

If RPC is not required, it is recommended that this services be removed to reduce the remote attack surface.[^cis-policy]

# Remediation

```text
Run the following command to remove rpcbind: # apt purge rpcbind
```

# Mappings

- CIS Controls v8: [4.8](../safeguards/csc-v8-4.8.md)
- MITRE ATT&CK techniques: T1203, T1543, T1543.002
- MITRE ATT&CK mitigations: M1042

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38572.
