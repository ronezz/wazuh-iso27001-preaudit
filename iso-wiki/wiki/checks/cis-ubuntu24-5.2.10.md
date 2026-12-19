---
type: Check
title: 5.2.10 Ensure SSH PermitUserEnvironment is disabled.
description: CIS Ubuntu 24.04 recommendation evaluated by Wazuh SCA check 38641.
ids:
  cis: 5.2.10
  wazuh_check: 38641
  cis_csc_v8:
  - '4.1'
  cis_csc_v7:
  - '5.1'
  mitre_techniques:
  - T1021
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
content_sha256: 5546712b1e7e50e53f5193c3122b48ec4444377738db1e84046cbba641b61ba0
---

# Description

The PermitUserEnvironment option allows users to present environment options to the SSH daemon.[^cis-policy]

# Rationale

Permitting users the ability to set environment variables through the SSH daemon could potentially allow users to bypass security controls (e.g. setting an execution path that has SSH executing trojan'd programs).[^cis-policy]

# Remediation

```text
Edit the /etc/ssh/sshd_config file to set the parameter as follows: PermitUserEnvironment no
```

# Mappings

- CIS Controls v8: [4.1](../safeguards/csc-v8-4.1.md)
- MITRE ATT&CK techniques: T1021
- MITRE ATT&CK mitigations: M1042

# References

- SSHD_CONFIG(5)

[^cis-policy]: Wazuh SCA policy `cis_ubuntu24-04.yml`, check 38641.
